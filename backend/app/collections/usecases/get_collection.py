from app.collections.exceptions import CollectionNotFoundError
from app.collections.repo import CollectionRepository
from app.collections.schemas import CollectionSchema


class GetCollectionUseCase:
    """Одна подборка с товарами."""

    def __init__(self, collections: CollectionRepository) -> None:
        """Подключить подборки."""

        self.collections = collections

    async def execute(self, slug: str) -> CollectionSchema:
        """Одна подборка с товарами."""

        collection = await self.collections.get_active(slug)

        if collection is None:
            raise CollectionNotFoundError(slug)

        return CollectionSchema.model_validate(collection)
