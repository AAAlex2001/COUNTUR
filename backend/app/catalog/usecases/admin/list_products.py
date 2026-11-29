"""Сценарий админки: список товаров с поиском и отбором."""

from app.catalog.admin_products_repo import AdminProductFilters, AdminProductRepository
from app.catalog.admin_schemas import AdminCatalogQueryIn, AdminProductListOut


class ListProductsUseCase:
    """Все товары, включая черновики, в порядке показа в каталоге."""

    def __init__(self, products: AdminProductRepository) -> None:
        """Подключить товары."""

        self.products = products

    async def execute(self, query: AdminCatalogQueryIn) -> AdminProductListOut:
        """Все товары, включая черновики, в порядке показа в каталоге."""

        search = query.q.strip() if query.q else None
        filters = AdminProductFilters(
            search=search, category_id=query.category_id, status=query.status
        )

        items = await self.products.list_all(filters, query.limit, query.offset)
        total = await self.products.count_all(filters)

        return AdminProductListOut.from_products(items, total)
