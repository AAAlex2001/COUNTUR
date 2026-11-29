"""Сценарий админки: создать категорию."""

from app.catalog.admin_categories_repo import AdminCategoryRepository
from app.catalog.admin_schemas import AdminCategoryCreateIn, AdminCategoryOut
from app.catalog.models import Category
from app.core.slugs import make_slug


class CreateCategoryUseCase:
    """Создать категорию. Без slug он составляется из названия."""

    def __init__(self, categories: AdminCategoryRepository) -> None:
        """Подключить категории."""

        self.categories = categories

    async def execute(self, payload: AdminCategoryCreateIn) -> AdminCategoryOut:
        """Вернуть сохранённую категорию."""

        slug = payload.slug or make_slug(payload.name)
        category = Category(slug=slug, name=payload.name, sort_order=payload.sort_order)

        category = await self.categories.add(category)

        return AdminCategoryOut.from_category(category)
