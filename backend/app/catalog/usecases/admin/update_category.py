"""Сценарий админки: изменить категорию."""

from app.catalog.admin_categories_repo import AdminCategoryRepository
from app.catalog.admin_schemas import AdminCategoryOut, AdminCategoryUpdateIn
from app.catalog.exceptions import CategoryNotFoundError


class UpdateCategoryUseCase:
    """Изменить название, адрес или порядок категории."""

    def __init__(self, categories: AdminCategoryRepository) -> None:
        """Подключить категории."""

        self.categories = categories

    async def execute(self, category_id: int, payload: AdminCategoryUpdateIn) -> AdminCategoryOut:
        """Вернуть обновлённую категорию."""

        category = await self.categories.get_by_id(category_id)
        if category is None:
            raise CategoryNotFoundError(category_id)

        if payload.slug is not None:
            await self.categories.change_slug(category, payload.slug)
        if payload.name is not None:
            category.name = payload.name
        if payload.sort_order is not None:
            category.sort_order = payload.sort_order

        category = await self.categories.save(category.id)

        return AdminCategoryOut.from_category(category)
