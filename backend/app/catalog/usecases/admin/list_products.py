from app.catalog.admin_products_repo import AdminProductRepository
from app.catalog.admin_schemas import (
    AdminCatalogQuery,
    ProductAdminListSchema,
    ProductAdminSchema,
)
from app.catalog.filters import AdminProductFilters


class ListProductsUseCase:
    """Все товары, включая черновики, в порядке показа в каталоге."""

    def __init__(self, products: AdminProductRepository) -> None:
        """Подключить товары."""

        self.products = products

    async def execute(self, query: AdminCatalogQuery) -> ProductAdminListSchema:
        """Все товары, включая черновики, в порядке показа в каталоге."""

        search = query.q.strip() if query.q else None
        filters = AdminProductFilters(search, query.category_id, query.status)

        items = await self.products.list_all(filters, query.limit, query.offset)
        total = await self.products.count_all(filters)

        return ProductAdminListSchema(
            products=[ProductAdminSchema.model_validate(item) for item in items],
            total=total,
        )
