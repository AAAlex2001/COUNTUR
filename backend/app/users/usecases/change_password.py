"""Сценарий смены пароля покупателя."""

import asyncio

from app.auth.repo import AuthSessionRepository
from app.core.tokens import TokenRole
from app.users.exceptions import InvalidCurrentPasswordError
from app.users.models import User
from app.users.passwords import hash_password, verify_password
from app.users.repo import UserRepository
from app.users.schemas import PasswordChangeIn
from app.users.validators import validate_password


class ChangePasswordUseCase:
    """Смена пароля."""

    def __init__(self, users: UserRepository, sessions: AuthSessionRepository) -> None:
        """Подключить покупателей и сессии."""

        self.users = users
        self.sessions = sessions

    async def execute(self, user: User, payload: PasswordChangeIn) -> None:
        """Сменить пароль и отозвать все сессии покупателя одним коммитом."""

        validate_password(payload.new_password)

        password_matches = await asyncio.to_thread(
            verify_password, payload.current_password, user.password_hash
        )
        if not password_matches:
            raise InvalidCurrentPasswordError("Неверный текущий пароль")

        password_hash = await asyncio.to_thread(hash_password, payload.new_password)
        replaced = await self.users.replace_password(user, password_hash)
        if not replaced:
            raise InvalidCurrentPasswordError("Неверный текущий пароль")

        await self.sessions.revoke_all(str(user.id), TokenRole.CUSTOMER)
