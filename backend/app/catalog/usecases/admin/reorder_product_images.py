"""Сценарий админки: расставить фото товара по порядку."""

from app.catalog.admin_products_repo import AdminProductRepository
from app.catalog.admin_schemas import AdminImageOrderIn, AdminProductOut
from app.catalog.exceptions import (
    InvalidProductError,
    ProductNotFoundError,
)


class ReorderProductImagesUseCase:
    """Расставить фото товара в новом порядке. Первое становится главным."""

    def __init__(self, products: AdminProductRepository) -> None:
        """Подключить товары."""

        self.products = products

    async def execute(self, product_id: int, payload: AdminImageOrderIn) -> AdminProductOut:
        """Вернуть товар с новым порядком фото. В списке должны быть все фото товара."""

        product = await self.products.lock_by_id(product_id)
        if product is None:
            raise ProductNotFoundError(product_id)

        images = {image.id: image for image in product.images}
        image_ids = payload.image_ids

        if len(image_ids) != len(images) or set(image_ids) != set(images):
            raise InvalidProductError("Передайте идентификаторы всех фото товара по одному разу")

        for position, image_id in enumerate(image_ids):
            images[image_id].sort_order = position

        product = await self.products.save(product)

        return AdminProductOut.from_product(product)
