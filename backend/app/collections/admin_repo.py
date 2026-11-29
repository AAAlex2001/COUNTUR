"""Запросы к подборкам для админки."""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.collections.models import Collection
from app.core.slugs import free_slug


class AdminCollectionRepository:
    """Управление подборками."""

    def __init__(self, db: AsyncSession) -> None:
        """Подключить базу данных."""

        self.db = db

    async def list_all(self) -> list[Collection]:
        """Все подборки для админки, включая выключенные."""

        query = select(Collection).order_by(Collection.sort_order, Collection.title)
        return list(await self.db.scalars(query))

    async def get_by_id(self, collection_id: int) -> Collection | None:
        """Найти подборку."""

        return await self.db.get(Collection, collection_id)

    async def lock_by_id(self, collection_id: int) -> Collection | None:
        """Открыть подборку для изменения."""

        return await self.db.get(Collection, collection_id, with_for_update=True)

    async def change_slug(self, collection: Collection, wanted: str) -> None:
        """Поставить подборке свободный адрес."""

        collection.slug = await free_slug(self.db, collection, wanted)

    async def add(self, collection: Collection) -> Collection:
        """Создать подборку со свободным адресом."""

        collection.slug = await free_slug(self.db, collection, collection.slug)
        self.db.add(collection)

        return await self.save(collection)

    async def save(self, collection: Collection) -> Collection:
        """Сохранить подборку."""

        await self.db.commit()

        return await self.reload(collection.id)

    async def delete(self, collection: Collection) -> None:
        """Удалить подборку. Сами товары остаются."""

        await self.db.delete(collection)
        await self.db.commit()

    async def reload(self, collection_id: int) -> Collection:
        """Загрузить подборку с товарами."""

        query = (
            select(Collection)
            .where(Collection.id == collection_id)
            .execution_options(populate_existing=True)
        )
        result = await self.db.execute(query)

        return result.scalar_one()
