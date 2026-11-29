"""Сценарий админки: изменить параметр категории."""

from app.catalog.admin_categories_repo import AdminCategoryRepository
from app.catalog.admin_schemas import AdminAttributeUpdateIn, AdminCategoryOut
from app.catalog.exceptions import AttributeNotFoundError


class UpdateAttributeUseCase:
    """Изменить параметр категории."""

    def __init__(self, categories: AdminCategoryRepository) -> None:
        """Подключить категории."""

        self.categories = categories

    async def execute(
        self, attribute_id: int, payload: AdminAttributeUpdateIn
    ) -> AdminCategoryOut:
        """Вернуть категорию с обновлённым параметром."""

        attribute = await self.categories.get_attribute(attribute_id)
        if attribute is None:
            raise AttributeNotFoundError(attribute_id)

        if payload.name is not None:
            attribute.name = payload.name
        if payload.group is not None:
            attribute.group = payload.group
        if payload.is_filterable is not None:
            attribute.is_filterable = payload.is_filterable
        if payload.sort_order is not None:
            attribute.sort_order = payload.sort_order

        category = await self.categories.save(attribute.category_id)

        return AdminCategoryOut.from_category(category)
