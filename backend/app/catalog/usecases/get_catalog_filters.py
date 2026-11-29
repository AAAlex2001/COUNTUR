"""Сценарий витрины: варианты для панели фильтров каталога."""

from app.catalog.categories_repo import CategoryRepository
from app.catalog.exceptions import CategoryNotFoundError
from app.catalog.filters_repo import CatalogFilterRepository
from app.catalog.models import Attribute
from app.catalog.schemas import CatalogFiltersOut


class GetCatalogFiltersUseCase:
    """Фильтры каталога."""

    def __init__(self, categories: CategoryRepository, options: CatalogFilterRepository) -> None:
        """Подключить категории и доступные для них значения."""

        self.categories = categories
        self.options = options

    async def execute(self, category_slug: str | None) -> CatalogFiltersOut:
        """Собрать фильтры для каталога или выбранной категории."""

        category_id: int | None = None
        attributes: list[Attribute] = []
        values: dict[int, list[str]] = {}
        if category_slug:
            category = await self.categories.get_by_slug(category_slug)
            if category is None:
                raise CategoryNotFoundError(category_slug)

            category_id = category.id
            values = await self.options.list_spec_values(category.id)
            attributes = [attribute for attribute in category.attributes if attribute.id in values]

        price_min, price_max = await self.options.price_bounds(category_id)
        brands = await self.options.list_brands(category_id)

        return CatalogFiltersOut.from_options(price_min, price_max, brands, attributes, values)
