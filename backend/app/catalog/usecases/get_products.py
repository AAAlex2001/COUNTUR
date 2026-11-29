"""Сценарий витрины: список товаров с поиском, фильтрами и сортировкой."""

from app.catalog.products_repo import ProductFilters, ProductRepository
from app.catalog.schemas import CatalogQueryIn, ProductListOut
from app.catalog.validators import parse_spec_filters, validate_price_range


class GetProductsUseCase:
    """Список опубликованных товаров с поиском, фильтрами и сортировкой."""

    def __init__(self, products: ProductRepository) -> None:
        """Подключить товары."""

        self.products = products

    async def execute(self, query: CatalogQueryIn) -> ProductListOut:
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

        return ProductListOut.from_products(items, total)
