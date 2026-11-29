"""Администратор: сборка сценариев входа, cookie с токеном, защита админских ручек."""

from typing import Annotated

from fastapi import Depends, Request, Response

from app.admin.usecases.get_current_admin import GetCurrentAdminUseCase
from app.admin.usecases.login_admin import LoginAdminUseCase
from app.auth.repo import AuthSessionRepository
from app.core.config import Settings, get_settings
from app.core.database import DatabaseSession

ADMIN_COOKIE = "admin_token"
SECONDS_IN_DAY = 60 * 60 * 24


def get_login_usecase(
    db: DatabaseSession,
    settings: Annotated[Settings, Depends(get_settings)],
) -> LoginAdminUseCase:
    """Собрать сценарий входа администратора."""

    return LoginAdminUseCase(
        settings=settings,
        sessions=AuthSessionRepository(db),
    )


def get_current_admin_usecase(
    db: DatabaseSession,
    settings: Annotated[Settings, Depends(get_settings)],
) -> GetCurrentAdminUseCase:
    """Собрать сценарий проверки входа администратора."""

    return GetCurrentAdminUseCase(
        settings=settings,
        sessions=AuthSessionRepository(db),
    )


def set_admin_cookie(response: Response, token: str) -> None:
    """Положить токен в httponly-cookie: JavaScript её не видит, браузер шлёт сам."""

    settings = get_settings()

    response.set_cookie(
        ADMIN_COOKIE,
        token,
        max_age=settings.jwt_expires_days * SECONDS_IN_DAY,
        httponly=True,
        samesite="strict",
        secure=settings.cookie_secure,
        path="/",
    )


def clear_admin_cookie(response: Response) -> None:
    """Удалить cookie с токеном."""

    response.delete_cookie(ADMIN_COOKIE, path="/")


async def require_admin(
    request: Request,
    usecase: Annotated[GetCurrentAdminUseCase, Depends(get_current_admin_usecase)],
) -> None:
    """Пропустить запрос, только если в cookie действующий вход администратора, иначе 401."""

    await usecase.execute(request.cookies.get(ADMIN_COOKIE))
