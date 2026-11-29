"""Сценарий витрины: страница товара."""

from app.catalog.exceptions import ProductNotFoundError
from app.catalog.products_repo import ProductRepository
from app.catalog.schemas import ProductOut


class GetProductUseCase:
    """Товар целиком: фото, описание, характеристики."""

    def __init__(self, products: ProductRepository) -> None:
        """Подключить товары."""

        self.products = products

    async def execute(self, slug: str) -> ProductOut:
        """Товар целиком: фото, описание, характеристики."""

        product = await self.products.get_published(slug)
        if product is None:
            raise ProductNotFoundError(slug)

        return ProductOut.from_product(product)
