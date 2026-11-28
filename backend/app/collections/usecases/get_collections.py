from app.collections.repo import CollectionRepository
from app.collections.schemas import CollectionSchema, Placement


class GetCollectionsUseCase:
    """Подборки с товарами."""

    def __init__(self, collections: CollectionRepository) -> None:
        """Подключить подборки."""

        self.collections = collections

    async def execute(self, placement: Placement | None) -> list[CollectionSchema]:
        """Подборки с товарами."""

        items = await self.collections.list_active(placement)

        return [CollectionSchema.model_validate(item) for item in items if item.published_products]
