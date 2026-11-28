"""Границы зависимостей бэкенда."""

import ast
from collections.abc import Iterator
from importlib.util import resolve_name
from pathlib import Path

APP = Path(__file__).resolve().parents[1] / "app"
REPOSITORIES = {"repo", "repository", "repositories"}
HTTP = {"fastapi", "starlette", "routes", "admin_routes", "dependencies", "admin_dependencies"}


def imported_names(path: Path) -> Iterator[str]:
    """Прочитать импорты модуля."""

    package = ".".join(path.parent.relative_to(APP.parent).parts)
    module = ast.parse(path.read_text(encoding="utf-8-sig"))
    for node in ast.walk(module):
        if isinstance(node, ast.Import):
            yield from (alias.name for alias in node.names)
        elif isinstance(node, ast.ImportFrom):
            source = resolve_name("." * node.level + (node.module or ""), package)
            yield from (f"{source}.{alias.name}" for alias in node.names)


def is_repository(parts: tuple[str, ...] | list[str]) -> bool:
    """Распознать модуль репозитория."""

    return any(part in REPOSITORIES or part.endswith("_repo") for part in parts)


def test_use_cases_and_repositories_respect_layer_boundaries() -> None:
    violations = []
    for path in APP.rglob("*.py"):
        module = path.relative_to(APP).with_suffix("")
        if "usecases" in module.parts:
            forbidden = HTTP | {"usecases", "sqlalchemy"}
        elif is_repository(module.parts):
            forbidden = HTTP | REPOSITORIES | {"usecases"}
        else:
            continue

        for name in imported_names(path):
            parts = name.split(".")
            if forbidden.intersection(parts) or (
                is_repository(module.parts) and is_repository(parts)
            ):
                violations.append(f"{module} -> {name}")

    assert not violations, "\n".join(sorted(violations))


def test_each_route_calls_one_use_case() -> None:
    violations = []
    for path in [APP / "main.py", *APP.rglob("*routes.py")]:
        tree = ast.parse(path.read_text(encoding="utf-8"))
        for route in tree.body:
            if not isinstance(route, (ast.FunctionDef, ast.AsyncFunctionDef)):
                continue
            if not any(
                ast.unparse(d).startswith(("router.", "app.")) for d in route.decorator_list
            ):
                continue
            calls = [
                node
                for node in ast.walk(route)
                if isinstance(node, ast.Call)
                and isinstance(node.func, ast.Attribute)
                and node.func.attr == "execute"
            ]
            if len(calls) != 1:
                violations.append(f"{path.relative_to(APP)}: {route.name}")

    assert not violations, "\n".join(violations)


def test_use_case_file_matches_its_class() -> None:
    for path in APP.rglob("*.py"):
        if "usecases" not in path.parts or path.name == "__init__.py":
            continue

        tree = ast.parse(path.read_text(encoding="utf-8"))
        classes = [node.name for node in tree.body if isinstance(node, ast.ClassDef)]
        expected = "".join(word.capitalize() for word in path.stem.split("_")) + "UseCase"

        assert classes == [expected], str(path.relative_to(APP))


def test_admin_routes_use_admin_dependencies_and_use_cases() -> None:
    for path in APP.glob("*/admin_routes.py"):
        feature = f"app.{path.parent.name}"
        for name in imported_names(path):
            assert not name.startswith(f"{feature}.dependencies."), name
            if name.startswith(f"{feature}.usecases."):
                assert name.startswith(f"{feature}.usecases.admin."), name
