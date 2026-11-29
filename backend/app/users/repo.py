"""Запросы к таблице покупателей."""

from asyncpg.exceptions import UniqueViolationError
from sqlalchemy import select, update
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.users.exceptions import EmailAlreadyTakenError
from app.users.models import User


def is_email_taken(error: IntegrityError) -> bool:
    """Проверить, что запись упала на уникальном email (ограничение users_email_key)."""

    cause = error.orig.__cause__
    return isinstance(cause, UniqueViolationError) and cause.constraint_name == "users_email_key"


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

        query = select(User).where(User.email == email)
        return await self.db.scalar(query)

    async def add(self, user: User) -> None:
        """Записать покупателя без коммита. Занятый email превращается в EmailAlreadyTakenError."""

        self.db.add(user)
        try:
            await self.db.flush()
        except IntegrityError as error:
            await self.db.rollback()
            if is_email_taken(error):
                raise EmailAlreadyTakenError("На этот email уже есть аккаунт") from error
            raise

    async def save(self, user: User) -> None:
        """Записать изменения покупателя через add и закоммитить."""

        await self.add(user)
        await self.db.commit()

    async def replace_password(self, user: User, password_hash: str) -> bool:
        """Заменить пароль без коммита, если его не сменили параллельно. False — уже сменили."""

        query = (
            update(User)
            .where(User.id == user.id, User.password_hash == user.password_hash)
            .values(password_hash=password_hash)
            .returning(User.id)
        )
        changed_id = await self.db.scalar(query)
        return changed_id is not None
