"""Сценарий входа покупателя по email и паролю."""

import asyncio

from app.auth.repo import AuthSessionRepository
from app.core.tokens import AuthToken, TokenRole, create_token
from app.users.exceptions import InvalidCredentialsError
from app.users.passwords import verify_password
from app.users.repo import UserRepository
from app.users.schemas import UserLoginSchema, UserSchema
from app.users.validators import normalize_email


class LoginUserUseCase:
    """Найти покупателя по email и сверить пароль с хешем."""

    def __init__(self, users: UserRepository, sessions: AuthSessionRepository) -> None:
        """Подключить покупателей и сессии."""

        self.users = users
        self.sessions = sessions

    async def execute(self, payload: UserLoginSchema) -> tuple[UserSchema, AuthToken]:
        """Открыть сессию покупателя по email и паролю."""

        user = await self.users.get_by_email(normalize_email(payload.email))
        if user is None:
            raise InvalidCredentialsError("Неверный email или пароль")

        password_matches = await asyncio.to_thread(
            verify_password, payload.password, user.password_hash
        )
        if not password_matches:
            raise InvalidCredentialsError("Неверный email или пароль")

        token = create_token(str(user.id), TokenRole.CUSTOMER)
        await self.sessions.create(token)
        return UserSchema.model_validate(user), token
