from asyncpg.exceptions import UniqueViolationError
from sqlalchemy import delete, select, update
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth.models import AuthSession
from app.core.tokens import TokenRole
from app.users.exceptions import EmailAlreadyTakenError
from app.users.models import User


class UserRepository:
    """Покупатели."""

    def __init__(self, db: AsyncSession) -> None:
        """Подключить сессию базы."""

        self.db = db

    async def get_by_id(self, user_id: int) -> User | None:
        """Найти покупателя по номеру."""

        return await self.db.get(User, user_id)

    async def get_by_email(self, email: str) -> User | None:
        """Найти покупателя по почте."""

        return await self.db.scalar(select(User).where(User.email == email))

    async def save_changes(self, user: User) -> User:
        """Записать данные покупателя."""

        self.db.add(user)
        try:
            await self.db.flush()
        except IntegrityError as error:
            await self.db.rollback()
            cause = error.orig.__cause__
            if (
                isinstance(cause, UniqueViolationError)
                and cause.constraint_name == "users_email_key"
            ):
                raise EmailAlreadyTakenError("На этот email уже есть аккаунт") from error
            raise

        return user

    async def save(self, user: User) -> User:
        """Сохранить профиль покупателя."""

        await self.save_changes(user)
        await self.db.commit()
        return user

    async def replace_password(self, user: User, password_hash: str) -> bool:
        """Заменить проверенный пароль."""

        changed = await self.db.scalar(
            update(User)
            .where(User.id == user.id, User.password_hash == user.password_hash)
            .values(password_hash=password_hash)
            .returning(User.id)
        )
        if changed is None:
            await self.db.rollback()
            return False

        await self.db.execute(
            delete(AuthSession).where(
                AuthSession.subject == str(user.id),
                AuthSession.role == TokenRole.CUSTOMER.value,
            )
        )
        await self.db.commit()
        return True
