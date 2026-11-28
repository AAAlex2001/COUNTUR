from app.catalog.admin_categories_repo import AdminCategoryRepository
from app.catalog.exceptions import (
    CategoryInUseError,
    CategoryNotFoundError,
)


class DeleteCategoryUseCase:
    """Удалить пустую категорию."""

    def __init__(self, categories: AdminCategoryRepository) -> None:
        """Подключить категории."""

        self.categories = categories

    async def execute(self, category_id: int) -> None:
        """Удалить категорию."""

        category = await self.categories.get_by_id(category_id)
        if category is None:
            raise CategoryNotFoundError(category_id)

        if await self.categories.has_products(category.id):
            raise CategoryInUseError(category.name)

        await self.categories.delete(category)
