"""Сценарий регистрации покупателя."""

import asyncio

from app.auth.repo import AuthSessionRepository
from app.core.tokens import AuthToken, TokenRole, create_token
from app.users.exceptions import EmailAlreadyTakenError
from app.users.models import User
from app.users.passwords import hash_password
from app.users.repo import UserRepository
from app.users.schemas import UserOut, UserRegisterIn
from app.users.validators import normalize_email, validate_password


class RegisterUserUseCase:
    """Регистрация покупателя."""

    def __init__(self, users: UserRepository, sessions: AuthSessionRepository) -> None:
        """Подключить покупателей и сессии."""

        self.users = users
        self.sessions = sessions

    async def execute(self, payload: UserRegisterIn) -> tuple[UserOut, AuthToken]:
        """Создать аккаунт и сразу открыть сессию. Покупатель и сессия коммитятся вместе."""

        email = normalize_email(payload.email)
        validate_password(payload.password)

        existing_user = await self.users.get_by_email(email)
        if existing_user is not None:
            raise EmailAlreadyTakenError(email)

        password_hash = await asyncio.to_thread(hash_password, payload.password)
        user = User(name=payload.name, email=email, password_hash=password_hash)

        await self.users.add(user)

        token = create_token(str(user.id), TokenRole.CUSTOMER)
        await self.sessions.create(token)

        return UserOut.from_user(user), token
