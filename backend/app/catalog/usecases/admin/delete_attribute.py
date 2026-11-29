"""Сценарий админки: удалить параметр категории."""

from app.catalog.admin_categories_repo import AdminCategoryRepository
from app.catalog.exceptions import AttributeNotFoundError


class DeleteAttributeUseCase:
    """Удаление параметра."""

    def __init__(self, categories: AdminCategoryRepository) -> None:
        """Подключить категории."""

        self.categories = categories

    async def execute(self, attribute_id: int) -> None:
        """Удаление параметра."""

        attribute = await self.categories.get_attribute(attribute_id)
        if attribute is None:
            raise AttributeNotFoundError(attribute_id)

        await self.categories.delete_attribute(attribute)
