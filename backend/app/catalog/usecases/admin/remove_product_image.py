"""Сценарий админки: удалить фото товара."""

from app.catalog.admin_products_repo import AdminProductRepository
from app.catalog.admin_schemas import AdminProductOut
from app.catalog.exceptions import (
    ImageNotFoundError,
    LastProductImageError,
    ProductNotFoundError,
)
from app.catalog.models import PublicationStatus
from app.core.uploads import remove_image


class RemoveProductImageUseCase:
    """Удалить фото товара из галереи и с диска."""

    def __init__(self, products: AdminProductRepository) -> None:
        """Подключить товары."""

        self.products = products

    async def execute(self, product_id: int, image_id: int) -> AdminProductOut:
        """Вернуть товар без фото."""

        product = await self.products.lock_by_id(product_id)
        if product is None:
            raise ProductNotFoundError(product_id)

        images = {image.id: image for image in product.images}
        image = images.get(image_id)
        if image is None:
            raise ImageNotFoundError(image_id)

        if product.status == PublicationStatus.PUBLISHED and len(product.images) == 1:
            raise LastProductImageError(
                "У опубликованного товара должно остаться хотя бы одно фото"
            )

        path = image.path
        product.images.remove(image)

        product = await self.products.save(product)
        remove_image(path)

        return AdminProductOut.from_product(product)
