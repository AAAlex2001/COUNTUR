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

        stmt = (
            select(Collection)
            .where(Collection.is_active.is_(True))
            .order_by(Collection.sort_order, Collection.title)
        )

        if placement == "home":
            stmt = stmt.where(Collection.show_on_home.is_(True))

        if placement == "catalog":
            stmt = stmt.where(Collection.show_in_catalog.is_(True))

        result = await self.db.execute(stmt)

        return list(result.scalars().all())

    async def get_active(self, slug: str) -> Collection | None:
        """Включённая подборка по slug. Выключенная считается ненайденной."""

        stmt = select(Collection).where(Collection.slug == slug, Collection.is_active.is_(True))
        result = await self.db.execute(stmt)

        return result.scalar_one_or_none()
