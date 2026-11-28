from app.catalog.admin_products_repo import AdminProductRepository
from app.catalog.admin_schemas import ProductAdminSchema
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

    async def execute(self, product_id: int, image_id: int) -> ProductAdminSchema:
        """Вернуть товар без фото."""

        product = await self.products.lock_by_id(product_id)
        if product is None:
            raise ProductNotFoundError(product_id)

        image = next((item for item in product.images if item.id == image_id), None)
        if image is None:
            raise ImageNotFoundError(image_id)

        if product.status == PublicationStatus.PUBLISHED and len(product.images) == 1:
            raise LastProductImageError(
                "У опубликованного товара должно остаться хотя бы одно фото"
            )

        path = image.path
        product.images.remove(image)

        updated = await self.products.save(product)
        remove_image(path)

        return ProductAdminSchema.model_validate(updated)
