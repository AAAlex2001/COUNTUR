from app.catalog.exceptions import ProductNotFoundError
from app.catalog.product_details import ProductSchema
from app.catalog.products_repo import ProductRepository


class GetProductUseCase:
    """Товар целиком: фото, описание, характеристики."""

    def __init__(self, products: ProductRepository) -> None:
        """Подключить товары."""

        self.products = products

    async def execute(self, slug: str) -> ProductSchema:
        """Товар целиком: фото, описание, характеристики."""

        product = await self.products.get_published(slug)
        if product is None:
            raise ProductNotFoundError(slug)

        return ProductSchema.model_validate(product)
