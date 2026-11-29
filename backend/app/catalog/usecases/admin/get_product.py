"""Сценарий админки: открыть товар для редактирования."""

from app.catalog.admin_products_repo import AdminProductRepository
from app.catalog.admin_schemas import AdminProductOut
from app.catalog.exceptions import ProductNotFoundError


class GetProductUseCase:
    """Товар для редактирования."""

    def __init__(self, products: AdminProductRepository) -> None:
        """Подключить товары."""

        self.products = products

    async def execute(self, product_id: int) -> AdminProductOut:
        """Товар для редактирования."""

        product = await self.products.get_by_id(product_id)
        if product is None:
            raise ProductNotFoundError(product_id)

        return AdminProductOut.from_product(product)
