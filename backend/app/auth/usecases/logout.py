from app.auth.repo import AuthSessionRepository
from app.core.tokens import TokenRole


class LogoutUseCase:
    """Выход из аккаунта."""

    def __init__(self, sessions: AuthSessionRepository) -> None:
        """Подключить сессии."""

        self.sessions = sessions

    async def execute(self, token: str | None, role: TokenRole) -> None:
        """Завершить текущую сессию."""

        await self.sessions.revoke_token(token, role)
