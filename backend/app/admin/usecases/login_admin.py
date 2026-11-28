"""Сценарий входа администратора по логину и паролю из настроек окружения."""

from secrets import compare_digest

from app.admin.exceptions import InvalidCredentialsError
from app.admin.schemas import AdminLoginSchema, AdminOutSchema
from app.admin.validators import normalize_login
from app.auth.repo import AuthSessionRepository
from app.core.config import Settings
from app.core.tokens import AuthToken, TokenRole, create_token


class LoginAdminUseCase:
    """Сверить логин и пароль с ADMIN_LOGIN и ADMIN_PASSWORD."""

    def __init__(self, settings: Settings, sessions: AuthSessionRepository) -> None:
        """Подключить настройки входа и сессии."""

        self.settings = settings
        self.sessions = sessions

    async def execute(self, payload: AdminLoginSchema) -> tuple[AdminOutSchema, AuthToken]:
        """Открыть сессию администратора."""

        login = normalize_login(self.settings.admin_login)

        login_matches = compare_digest(normalize_login(payload.login).encode(), login.encode())
        password_matches = compare_digest(
            payload.password.encode(), self.settings.admin_password.encode()
        )

        if not (login_matches and password_matches):
            raise InvalidCredentialsError("Неверный логин или пароль")

        token = create_token(login, TokenRole.ADMIN)
        await self.sessions.create(token)

        return AdminOutSchema(login=login), token
