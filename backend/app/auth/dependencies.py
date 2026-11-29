"""Сборка сценариев авторизации."""

from app.auth.repo import AuthSessionRepository
from app.auth.usecases.logout import LogoutUseCase
from app.core.database import DatabaseSession


def get_logout_usecase(db: DatabaseSession) -> LogoutUseCase:
    """Собрать сценарий выхода из аккаунта."""

    return LogoutUseCase(sessions=AuthSessionRepository(db))
