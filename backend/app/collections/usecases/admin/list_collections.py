from app.collections.admin_repo import AdminCollectionRepository
from app.collections.admin_schemas import CollectionAdminSchema


class ListCollectionsUseCase:
    """Все подборки, включая выключенные."""

    def __init__(self, collections: AdminCollectionRepository) -> None:
        """Подключить подборки."""

        self.collections = collections

    async def execute(self) -> list[CollectionAdminSchema]:
        """Все подборки, включая выключенные."""

        items = await self.collections.list_all()

        return [CollectionAdminSchema.model_validate(item) for item in items]
