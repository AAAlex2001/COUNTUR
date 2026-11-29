"""Границы зависимостей бэкенда."""

import ast
from collections.abc import Iterable
from importlib import import_module
from pathlib import Path

from app.core.error_handlers import ERROR_RESPONSES

APP = Path(__file__).resolve().parents[1] / "app"
REPOSITORIES = {"repo", "repository", "repositories"}
HTTP = {"fastapi", "starlette", "routes", "admin_routes", "dependencies", "admin_dependencies"}
DATABASE = {"sqlalchemy", "database"}
SCHEMAS = {"schemas", "admin_schemas"}


def is_repository(parts: Iterable[str]) -> bool:
    """Распознать модуль репозитория по частям имени: repo, repositories или *_repo."""

    return any(part in REPOSITORIES or part.endswith("_repo") for part in parts)


APP_FILES = list(APP.rglob("*.py"))
ROUTE_FILES = [APP / "main.py", *APP.rglob("*routes.py")]
USE_CASE_FILES = [path for path in APP_FILES if "usecases" in path.parts]
REPOSITORY_FILES = [
    path for path in APP_FILES if is_repository(path.relative_to(APP).with_suffix("").parts)
]


def read_tree(path: Path) -> ast.Module:
    """Разобрать модуль в синтаксическое дерево."""

    return ast.parse(path.read_text(encoding="utf-8-sig"))


def imported_names(path: Path) -> list[str]:
    """Собрать полные имена всего, что импортирует модуль."""

    names = []
    for node in ast.walk(read_tree(path)):
        if isinstance(node, ast.Import):
            names.extend(alias.name for alias in node.names)
        if isinstance(node, ast.ImportFrom):
            assert node.level == 0, f"{path}: в приложении только абсолютные импорты"
            names.extend(f"{node.module}.{alias.name}" for alias in node.names)

    return names


def all_imports(paths: Iterable[Path]) -> list[tuple[Path, str]]:
    """Собрать пары «модуль относительно app — импортированное имя» по всем файлам."""

    imports = []
    for path in paths:
        module = path.relative_to(APP)
        imports.extend((module, name) for name in imported_names(path))

    return imports


def top_level_classes(path: Path) -> list[ast.ClassDef]:
    """Найти классы, объявленные на верхнем уровне модуля."""

    classes = []
    for node in read_tree(path).body:
        if isinstance(node, ast.ClassDef):
            classes.append(node)

    return classes


def all_classes(paths: Iterable[Path]) -> list[tuple[Path, ast.ClassDef]]:
    """Собрать пары «модуль относительно app — класс верхнего уровня» по всем файлам."""

    classes = []
    for path in paths:
        module = path.relative_to(APP)
        classes.extend((module, node) for node in top_level_classes(path))

    return classes


def is_route(node: ast.stmt) -> bool:
    """Распознать функцию, повешенную на router.* или app.*."""

    if not isinstance(node, (ast.FunctionDef, ast.AsyncFunctionDef)):
        return False

    decorators = [ast.unparse(decorator) for decorator in node.decorator_list]
    return any(decorator.startswith(("router.", "app.")) for decorator in decorators)


def all_routes() -> list[tuple[Path, ast.FunctionDef | ast.AsyncFunctionDef]]:
    """Собрать пары «модуль относительно app — функция маршрута» по всем роутерам."""

    routes = []
    for path in ROUTE_FILES:
        module = path.relative_to(APP)
        functions = [node for node in read_tree(path).body if is_route(node)]
        routes.extend((module, function) for function in functions)

    return routes


def count_execute_calls(route: ast.AST) -> int:
    """Посчитать вызовы `.execute(...)` внутри функции."""

    calls = 0
    for node in ast.walk(route):
        if isinstance(node, ast.Call) and ast.unparse(node.func).endswith(".execute"):
            calls += 1

    return calls


def is_error_class(node: ast.ClassDef) -> bool:
    """Распознать класс ошибки по родителю с именем ...Error или ...Exception."""

    bases = [ast.unparse(base) for base in node.bases]
    return any(base.endswith(("Error", "Exception")) for base in bases)


def declared_errors() -> list[type]:
    """Собрать классы ошибок, объявленные в exceptions.py фич и core."""

    errors = []
    for path in APP.glob("*/exceptions.py"):
        module = import_module(f"app.{path.parent.name}.exceptions")
        classes = [value for value in vars(module).values() if isinstance(value, type)]
        errors.extend(error for error in classes if error.__module__ == module.__name__)

    return errors


def test_use_cases_do_not_import_http_database_or_other_use_cases() -> None:
    """Юзкейс не знает про HTTP, SQL и другие юзкейсы."""

    forbidden = HTTP | DATABASE | {"usecases"}
    violations = []
    for module, name in all_imports(USE_CASE_FILES):
        if forbidden.intersection(name.split(".")):
            violations.append(f"{module} -> {name}")

    assert not violations, "\n".join(sorted(violations))


def test_repositories_do_not_import_http_schemas_use_cases_or_other_repositories() -> None:
    """Репозиторий не знает про HTTP, схемы API, юзкейсы и чужие репозитории."""

    forbidden = HTTP | SCHEMAS | {"usecases"}
    violations = []
    for module, name in all_imports(REPOSITORY_FILES):
        parts = name.split(".")
        if forbidden.intersection(parts) or is_repository(parts):
            violations.append(f"{module} -> {name}")

    assert not violations, "\n".join(sorted(violations))


def test_routes_do_not_import_repositories_or_database() -> None:
    """Роутер получает юзкейс через зависимость и не трогает БД."""

    violations = []
    for module, name in all_imports(ROUTE_FILES):
        parts = name.split(".")
        if is_repository(parts) or DATABASE.intersection(parts):
            violations.append(f"{module} -> {name}")

    assert not violations, "\n".join(sorted(violations))


def test_each_route_calls_one_use_case() -> None:
    """Каждый маршрут вызывает ровно один execute()."""

    violations = []
    for module, route in all_routes():
        if count_execute_calls(route) != 1:
            violations.append(f"{module}: {route.name}")

    assert not violations, "\n".join(violations)


def test_use_case_file_matches_its_class() -> None:
    """Файл юзкейса содержит один класс с именем по файлу."""

    for path in USE_CASE_FILES:
        if path.name == "__init__.py":
            continue

        classes = [node.name for node in top_level_classes(path)]
        expected = "".join(word.capitalize() for word in path.stem.split("_")) + "UseCase"

        assert classes == [expected], str(path.relative_to(APP))


def test_admin_routes_use_admin_dependencies_and_use_cases() -> None:
    """Админский роутер берёт только админские зависимости и юзкейсы."""

    violations = []
    for module, name in all_imports(APP.glob("*/admin_routes.py")):
        feature = f"app.{module.parts[0]}"
        public_dependency = name.startswith(f"{feature}.dependencies.")
        public_use_case = name.startswith(f"{feature}.usecases.")
        admin_use_case = name.startswith(f"{feature}.usecases.admin.")
        if public_dependency or (public_use_case and not admin_use_case):
            violations.append(f"{module} -> {name}")

    assert not violations, "\n".join(sorted(violations))


def test_each_domain_error_has_http_response() -> None:
    """У каждой доменной ошибки есть HTTP-код в ERROR_RESPONSES."""

    missing = []
    for error in declared_errors():
        if error not in ERROR_RESPONSES:
            missing.append(f"{error.__module__}.{error.__name__}")

    assert not missing, "\n".join(sorted(missing))


def test_schemas_name_their_own_class_instead_of_self() -> None:
    """Схемы пишут имя своего класса вместо typing.Self."""

    violations = []
    for module, name in all_imports(APP_FILES):
        if name == "typing.Self":
            violations.append(str(module))

    assert not violations, "\n".join(sorted(violations))


def test_errors_are_declared_only_in_exceptions_modules() -> None:
    """Классы ошибок объявлены только в exceptions.py."""

    violations = []
    for module, node in all_classes(APP_FILES):
        if module.name != "exceptions.py" and is_error_class(node):
            violations.append(f"{module}: {node.name}")

    assert not violations, "\n".join(sorted(violations))
