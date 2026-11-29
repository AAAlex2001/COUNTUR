"""Сценарий админки: список категорий с параметрами."""

from app.catalog.admin_categories_repo import AdminCategoryRepository
from app.catalog.admin_schemas import AdminCategoryOut


class ListCategoriesUseCase:
    """Все категории вместе с параметрами."""

    def __init__(self, categories: AdminCategoryRepository) -> None:
        """Подключить категории."""

        self.categories = categories

    async def execute(self) -> list[AdminCategoryOut]:
        """Все категории вместе с параметрами."""

        items = await self.categories.list_all()

        return [AdminCategoryOut.from_category(item) for item in items]
