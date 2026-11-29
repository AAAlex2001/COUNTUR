"""Сценарий проверки входа покупателя по cookie."""

from app.auth.exceptions import AuthenticationRequiredError
from app.auth.repo import AuthSessionRepository
from app.core.tokens import TokenRole, read_token
from app.users.models import User
from app.users.repo import UserRepository


class GetCurrentUserUseCase:
    """Текущая сессия покупателя."""

    def __init__(self, users: UserRepository, sessions: AuthSessionRepository) -> None:
        """Подключить покупателей и сессии."""

        self.users = users
        self.sessions = sessions

    async def execute(self, token: str | None) -> User:
        """Определить покупателя по токену."""

        claims = read_token(token, TokenRole.CUSTOMER)
        if claims is None or not claims.subject.isdigit():
            raise AuthenticationRequiredError()

        if not await self.sessions.is_active(claims):
            raise AuthenticationRequiredError()

        user = await self.users.get_by_id(int(claims.subject))
        if user is None:
            raise AuthenticationRequiredError()

        return user
