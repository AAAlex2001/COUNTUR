"""Сценарий списка подборок в админке."""

from app.collections.admin_repo import AdminCollectionRepository
from app.collections.admin_schemas import AdminCollectionOut


class ListCollectionsUseCase:
    """Все подборки, включая выключенные."""

    def __init__(self, collections: AdminCollectionRepository) -> None:
        """Подключить подборки."""

        self.collections = collections

    async def execute(self) -> list[AdminCollectionOut]:
        """Все подборки, включая выключенные."""

        collections = await self.collections.list_all()

        return [AdminCollectionOut.from_collection(collection) for collection in collections]
