"""Сценарий проверки входа администратора по cookie."""

from app.admin.schemas import AdminOut
from app.admin.validators import normalize_login
from app.auth.exceptions import AuthenticationRequiredError
from app.auth.repo import AuthSessionRepository
from app.core.config import Settings
from app.core.tokens import TokenRole, read_token


class GetCurrentAdminUseCase:
    """Текущая сессия администратора."""

    def __init__(self, settings: Settings, sessions: AuthSessionRepository) -> None:
        """Подключить настройки входа и сессии."""

        self.settings = settings
        self.sessions = sessions

    async def execute(self, token: str | None) -> AdminOut:
        """Определить администратора по токену."""

        claims = read_token(token, TokenRole.ADMIN)
        if claims is None or claims.subject != normalize_login(self.settings.admin_login):
            raise AuthenticationRequiredError()

        if not await self.sessions.is_active(claims):
            raise AuthenticationRequiredError()

        return AdminOut.from_login(claims.subject)
