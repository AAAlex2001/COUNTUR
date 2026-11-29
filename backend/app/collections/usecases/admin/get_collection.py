"""Сценарий открытия подборки в админке."""

from app.collections.admin_repo import AdminCollectionRepository
from app.collections.admin_schemas import AdminCollectionOut
from app.collections.exceptions import CollectionNotFoundError


class GetCollectionUseCase:
    """Подборка для редактирования."""

    def __init__(self, collections: AdminCollectionRepository) -> None:
        """Подключить подборки."""

        self.collections = collections

    async def execute(self, collection_id: int) -> AdminCollectionOut:
        """Подборка для редактирования."""

        collection = await self.collections.get_by_id(collection_id)
        if collection is None:
            raise CollectionNotFoundError(collection_id)

        return AdminCollectionOut.from_collection(collection)
