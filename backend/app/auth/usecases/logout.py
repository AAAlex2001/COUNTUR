"""Сценарий выхода из аккаунта покупателя или администратора."""

from app.auth.repo import AuthSessionRepository
from app.core.tokens import TokenRole, read_token


class LogoutUseCase:
    """Выход из аккаунта."""

    def __init__(self, sessions: AuthSessionRepository) -> None:
        """Подключить сессии."""

        self.sessions = sessions

    async def execute(self, token: str | None, role: TokenRole) -> None:
        """Завершить текущую сессию."""

        claims = read_token(token, role)
        if claims is None:
            return

        await self.sessions.revoke(claims)
