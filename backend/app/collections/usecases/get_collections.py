"""Сценарий списка подборок на сайте."""

from app.collections.repo import CollectionRepository
from app.collections.schemas import CollectionOut, Placement


class GetCollectionsUseCase:
    """Подборки с товарами."""

    def __init__(self, collections: CollectionRepository) -> None:
        """Подключить подборки."""

        self.collections = collections

    async def execute(self, placement: Placement | None) -> list[CollectionOut]:
        """Подборки с опубликованными товарами. Пустые подборки не показываются."""

        collections = await self.collections.list_active(placement)
        filled = [collection for collection in collections if collection.published_products]

        return [CollectionOut.from_collection(collection) for collection in filled]
