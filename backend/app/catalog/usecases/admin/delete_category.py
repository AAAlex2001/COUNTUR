"""Сценарий админки: удалить пустую категорию."""

from app.catalog.admin_categories_repo import AdminCategoryRepository
from app.catalog.exceptions import CategoryNotFoundError


class DeleteCategoryUseCase:
    """Удалить пустую категорию."""

    def __init__(self, categories: AdminCategoryRepository) -> None:
        """Подключить категории."""

        self.categories = categories

    async def execute(self, category_id: int) -> None:
        """Удалить категорию. Если в ней есть товары, база откажет и будет CategoryInUseError."""

        category = await self.categories.get_by_id(category_id)
        if category is None:
            raise CategoryNotFoundError(category_id)

        await self.categories.delete(category)
