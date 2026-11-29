"""Сценарий админки: удалить товар вместе с фото."""

from app.catalog.admin_products_repo import AdminProductRepository
from app.catalog.exceptions import ProductNotFoundError
from app.core.uploads import remove_image


class DeleteProductUseCase:
    """Удалить товар вместе с файлами его фото."""

    def __init__(self, products: AdminProductRepository) -> None:
        """Подключить товары."""

        self.products = products

    async def execute(self, product_id: int) -> None:
        """Удалить товар и его фото с диска."""

        product = await self.products.lock_by_id(product_id)
        if product is None:
            raise ProductNotFoundError(product_id)

        paths = [image.path for image in product.images]

        await self.products.delete(product)

        for path in paths:
            remove_image(path)
