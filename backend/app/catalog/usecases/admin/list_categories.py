from app.catalog.admin_categories_repo import AdminCategoryRepository
from app.catalog.admin_schemas import CategoryAdminSchema


class ListCategoriesUseCase:
    """Все категории вместе с параметрами."""

    def __init__(self, categories: AdminCategoryRepository) -> None:
        """Подключить категории."""

        self.categories = categories

    async def execute(self) -> list[CategoryAdminSchema]:
        """Все категории вместе с параметрами."""

        items = await self.categories.list_all()

        return [CategoryAdminSchema.model_validate(item) for item in items]
