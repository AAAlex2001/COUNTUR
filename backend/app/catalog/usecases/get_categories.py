from app.catalog.categories_repo import CategoryRepository
from app.catalog.schemas import CategorySchema


class GetCategoriesUseCase:
    """Категории каталога с количеством товаров в каждой."""

    def __init__(self, categories: CategoryRepository) -> None:
        """Подключить категории."""

        self.categories = categories

    async def execute(self) -> list[CategorySchema]:
        """Категории каталога с количеством товаров в каждой."""

        items = await self.categories.list_with_counts()

        return [
            CategorySchema(
                id=category.id, slug=category.slug, name=category.name, products_count=count
            )
            for category, count in items
        ]
