"""Сценарий витрины: категории каталога."""

from app.catalog.categories_repo import CategoryRepository
from app.catalog.schemas import CategoryOut


class GetCategoriesUseCase:
    """Категории каталога с количеством товаров в каждой."""

    def __init__(self, categories: CategoryRepository) -> None:
        """Подключить категории."""

        self.categories = categories

    async def execute(self) -> list[CategoryOut]:
        """Категории каталога с количеством товаров в каждой."""

        items = await self.categories.list_with_counts()

        return [CategoryOut.from_category(category, count) for category, count in items]
