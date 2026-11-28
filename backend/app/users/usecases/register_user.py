import asyncio

from app.auth.repo import AuthSessionRepository
from app.core.tokens import AuthToken, TokenRole, create_token
from app.users.exceptions import EmailAlreadyTakenError
from app.users.models import User
from app.users.passwords import hash_password
from app.users.repo import UserRepository
from app.users.schemas import UserRegisterSchema, UserSchema
from app.users.validators import normalize_email, validate_password


class RegisterUserUseCase:
    """Регистрация покупателя."""

    def __init__(self, users: UserRepository, sessions: AuthSessionRepository) -> None:
        """Подключить покупателей."""

        self.users = users
        self.sessions = sessions

    async def execute(self, payload: UserRegisterSchema) -> tuple[UserSchema, AuthToken]:
        """Создать аккаунт покупателя."""

        email = normalize_email(payload.email)
        validate_password(payload.password)

        if await self.users.get_by_email(email) is not None:
            raise EmailAlreadyTakenError(email)

        password_hash = await asyncio.to_thread(hash_password, payload.password)
        user = User(name=payload.name, email=email, password_hash=password_hash)

        await self.users.save_changes(user)

        token = create_token(str(user.id), TokenRole.CUSTOMER)
        await self.sessions.create(token)
        return UserSchema.model_validate(user), token
