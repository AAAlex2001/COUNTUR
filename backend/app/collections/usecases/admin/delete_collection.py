"""Сценарий удаления подборки."""

from app.collections.admin_repo import AdminCollectionRepository
from app.collections.exceptions import CollectionNotFoundError


class DeleteCollectionUseCase:
    """Удаление подборки."""

    def __init__(self, collections: AdminCollectionRepository) -> None:
        """Подключить подборки."""

        self.collections = collections

    async def execute(self, collection_id: int) -> None:
        """Удаление подборки."""

        collection = await self.collections.lock_by_id(collection_id)
        if collection is None:
            raise CollectionNotFoundError(collection_id)

        await self.collections.delete(collection)
