"""Покупатели: сборка сценариев, cookie с токеном и защита ручек."""

from typing import Annotated

from fastapi import Depends, Request, Response

from app.auth.repo import AuthSessionRepository
from app.core.config import get_settings
from app.core.database import DatabaseSession
from app.users.models import User
from app.users.repo import UserRepository
from app.users.usecases.change_password import ChangePasswordUseCase
from app.users.usecases.get_current_user import GetCurrentUserUseCase
from app.users.usecases.login_user import LoginUserUseCase
from app.users.usecases.register_user import RegisterUserUseCase
from app.users.usecases.update_profile import UpdateProfileUseCase

USER_COOKIE = "user_token"
SECONDS_IN_DAY = 60 * 60 * 24


def get_register_usecase(db: DatabaseSession) -> RegisterUserUseCase:
    """Собрать сценарий регистрации."""

    return RegisterUserUseCase(
        users=UserRepository(db),
        sessions=AuthSessionRepository(db),
    )


def get_login_usecase(db: DatabaseSession) -> LoginUserUseCase:
    """Собрать сценарий входа покупателя."""

    return LoginUserUseCase(
        users=UserRepository(db),
        sessions=AuthSessionRepository(db),
    )


def get_update_profile_usecase(db: DatabaseSession) -> UpdateProfileUseCase:
    """Собрать сценарий изменения профиля."""

    return UpdateProfileUseCase(users=UserRepository(db))


def get_change_password_usecase(db: DatabaseSession) -> ChangePasswordUseCase:
    """Собрать сценарий смены пароля."""

    return ChangePasswordUseCase(
        users=UserRepository(db),
        sessions=AuthSessionRepository(db),
    )


def get_current_user_usecase(db: DatabaseSession) -> GetCurrentUserUseCase:
    """Собрать сценарий проверки входа покупателя."""

    return GetCurrentUserUseCase(
        users=UserRepository(db),
        sessions=AuthSessionRepository(db),
    )


def set_user_cookie(response: Response, token: str) -> None:
    """Положить токен в httponly-cookie: JavaScript её не видит, браузер шлёт сам."""

    settings = get_settings()

    response.set_cookie(
        USER_COOKIE,
        token,
        max_age=settings.jwt_expires_days * SECONDS_IN_DAY,
        httponly=True,
        samesite="lax",
        secure=settings.cookie_secure,
        path="/",
    )


def clear_user_cookie(response: Response) -> None:
    """Удалить cookie с токеном."""

    response.delete_cookie(USER_COOKIE, path="/")


async def require_user(
    request: Request,
    usecase: Annotated[GetCurrentUserUseCase, Depends(get_current_user_usecase)],
) -> User:
    """Получить покупателя по cookie или ответить 401."""

    return await usecase.execute(request.cookies.get(USER_COOKIE))


CurrentUser = Annotated[User, Depends(require_user)]
