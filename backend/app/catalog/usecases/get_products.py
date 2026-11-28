from app.catalog.filters import ProductFilters
from app.catalog.product_details import ProductCardSchema, ProductListSchema
from app.catalog.products_repo import ProductRepository
from app.catalog.schemas import CatalogQuery
from app.catalog.validators import parse_spec_filters, validate_price_range


class GetProductsUseCase:
    """Список опубликованных товаров с поиском, фильтрами и сортировкой."""

    def __init__(self, products: ProductRepository) -> None:
        """Подключить товары."""

        self.products = products

    async def execute(self, query: CatalogQuery) -> ProductListSchema:
        """Список опубликованных товаров с поиском, фильтрами и сортировкой."""

        validate_price_range(query.price_min, query.price_max)

        filters = ProductFilters(
            search=query.q.strip() if query.q else None,
            category_slugs=query.category,
            brand_slugs=query.brand,
            in_stock=query.in_stock,
            featured=query.featured,
            price_min=query.price_min,
            price_max=query.price_max,
            specs=parse_spec_filters(query.spec),
        )

        items = await self.products.list_published(filters, query.sort, query.limit, query.offset)
        total = await self.products.count_published(filters)

        return ProductListSchema(
            products=[ProductCardSchema.model_validate(item) for item in items],
            total=total,
        )
