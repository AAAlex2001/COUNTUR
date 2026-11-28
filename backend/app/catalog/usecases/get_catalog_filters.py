from app.catalog.categories_repo import CategoryRepository
from app.catalog.exceptions import CategoryNotFoundError
from app.catalog.filters_repo import CatalogFilterRepository
from app.catalog.models import Category
from app.catalog.product_details import BrandSchema
from app.catalog.schemas import AttributeFilterSchema, CatalogFiltersSchema
from app.catalog.validators import natural_key


class GetCatalogFiltersUseCase:
    """Фильтры каталога."""

    def __init__(self, categories: CategoryRepository, options: CatalogFilterRepository) -> None:
        """Подключить категории и доступные для них значения."""

        self.categories = categories
        self.options = options

    async def execute(self, category_slug: str | None) -> CatalogFiltersSchema:
        """Собрать фильтры для каталога или выбранной категории."""

        category_id = None
        attributes = []
        if category_slug:
            category = await self.categories.get_by_slug(category_slug)
            if category is None:
                raise CategoryNotFoundError(category_slug)

            category_id = category.id
            attributes = await self.list_attributes(category)

        price_min, price_max = await self.options.price_bounds(category_id)
        brands = await self.options.list_brands(category_id)

        return CatalogFiltersSchema(
            price_min=price_min,
            price_max=price_max,
            brands=[BrandSchema.model_validate(brand) for brand in brands],
            attributes=attributes,
        )

    async def list_attributes(self, category: Category) -> list[AttributeFilterSchema]:
        """Собрать значения характеристик в порядке категории."""

        values_by_attribute: dict[int, list[str]] = {}
        for attribute_id, value in await self.options.list_spec_values(category.id):
            values_by_attribute.setdefault(attribute_id, []).append(value)

        filters = []
        for attribute in category.attributes:
            values = values_by_attribute.get(attribute.id)
            if values:
                filters.append(
                    AttributeFilterSchema(
                        id=attribute.id,
                        group=attribute.group,
                        name=attribute.name,
                        values=sorted(values, key=natural_key),
                    )
                )

        return filters
