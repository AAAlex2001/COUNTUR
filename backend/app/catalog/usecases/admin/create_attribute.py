"""Сценарий админки: добавить параметр категории."""

from app.catalog.admin_categories_repo import AdminCategoryRepository
from app.catalog.admin_schemas import AdminAttributeCreateIn, AdminCategoryOut
from app.catalog.exceptions import CategoryNotFoundError
from app.catalog.models import Attribute


class CreateAttributeUseCase:
    """Добавить параметр в набор характеристик категории."""

    def __init__(self, categories: AdminCategoryRepository) -> None:
        """Подключить категории."""

        self.categories = categories

    async def execute(
        self, category_id: int, payload: AdminAttributeCreateIn
    ) -> AdminCategoryOut:
        """Вернуть категорию с новым параметром."""

        category = await self.categories.get_by_id(category_id)
        if category is None:
            raise CategoryNotFoundError(category_id)

        attribute = Attribute(
            category_id=category.id,
            group=payload.group,
            name=payload.name,
            is_filterable=payload.is_filterable,
            sort_order=payload.sort_order,
        )

        category = await self.categories.add_attribute(attribute)

        return AdminCategoryOut.from_category(category)
