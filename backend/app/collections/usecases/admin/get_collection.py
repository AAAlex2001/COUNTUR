from app.collections.admin_repo import AdminCollectionRepository
from app.collections.admin_schemas import CollectionAdminSchema
from app.collections.exceptions import CollectionNotFoundError


class GetCollectionUseCase:
    """Подборка для редактирования."""

    def __init__(self, collections: AdminCollectionRepository) -> None:
        """Подключить подборки."""

        self.collections = collections

    async def execute(self, collection_id: int) -> CollectionAdminSchema:
        """Подборка для редактирования."""

        collection = await self.collections.get_by_id(collection_id)
        if collection is None:
            raise CollectionNotFoundError(collection_id)

        return CollectionAdminSchema.model_validate(collection)
