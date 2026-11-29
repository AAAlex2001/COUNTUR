"""Сценарий входа администратора по логину и паролю из настроек окружения."""

from secrets import compare_digest

from app.admin.exceptions import InvalidCredentialsError
from app.admin.schemas import AdminLoginIn, AdminOut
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

    async def execute(self, payload: AdminLoginIn) -> tuple[AdminOut, AuthToken]:
        """Сверить логин и пароль (оба, без раннего выхода), открыть сессию и вернуть токен."""

        admin_login = normalize_login(self.settings.admin_login)
        login = normalize_login(payload.login)

        login_matches = compare_digest(login.encode(), admin_login.encode())
        password_matches = compare_digest(
            payload.password.encode(), self.settings.admin_password.encode()
        )
        if not (login_matches and password_matches):
            raise InvalidCredentialsError("Неверный логин или пароль")

        token = create_token(admin_login, TokenRole.ADMIN)
        await self.sessions.create(token)

        return AdminOut.from_login(admin_login), token
