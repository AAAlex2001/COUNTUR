"""Запросы к подборкам витрины."""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.collections.models import Collection


class CollectionRepository:
    """Подборки витрины."""

    def __init__(self, db: AsyncSession) -> None:
        """Подключить базу данных."""

        self.db = db

    async def list_active(self, placement: str | None) -> list[Collection]:
        """Включённые подборки по порядку. placement: home или catalog."""

        query = (
            select(Collection)
            .where(Collection.is_active.is_(True))
            .order_by(Collection.sort_order, Collection.title)
        )

        if placement == "home":
            query = query.where(Collection.show_on_home.is_(True))

        if placement == "catalog":
            query = query.where(Collection.show_in_catalog.is_(True))

        return list(await self.db.scalars(query))

    async def get_active(self, slug: str) -> Collection | None:
        """Включённая подборка по slug. Выключенная считается ненайденной."""

        query = select(Collection).where(Collection.slug == slug, Collection.is_active.is_(True))
        return await self.db.scalar(query)
