"""Запросы к покупателям для панели управления."""

from sqlalchemy import ColumnElement, func, or_, select, true
from sqlalchemy.ext.asyncio import AsyncSession

from app.users.models import User


def matches_search(search: str | None) -> ColumnElement[bool]:
    """Условие поиска по имени, фамилии и email; пустой поиск подходит всем."""

    if not search:
        return true()

    return or_(
        User.name.icontains(search, autoescape=True),
        User.last_name.icontains(search, autoescape=True),
        User.email.icontains(search, autoescape=True),
    )


class AdminUserRepository:
    """Покупатели в панели управления."""

    def __init__(self, db: AsyncSession) -> None:
        """Подключить сессию базы."""

        self.db = db

    async def get_by_id(self, user_id: int) -> User | None:
        """Найти покупателя по номеру."""

        return await self.db.get(User, user_id)

    async def list_users(self, search: str | None, limit: int, offset: int) -> list[User]:
        """Получить список покупателей."""

        query = (
            select(User)
            .where(matches_search(search))
            .order_by(User.created_at.desc(), User.id.desc())
            .limit(limit)
            .offset(offset)
        )
        users = await self.db.scalars(query)
        return list(users)

    async def count_users(self, search: str | None) -> int:
        """Посчитать найденных покупателей."""

        query = select(func.count()).select_from(User).where(matches_search(search))
        return await self.db.scalar(query) or 0
