"""Сценарий админки: загрузить фото товара."""

from app.catalog.admin_products_repo import AdminProductRepository
from app.catalog.admin_schemas import AdminProductOut
from app.catalog.exceptions import ProductNotFoundError
from app.catalog.models import ProductImage
from app.core.uploads import ImageUpload, remove_image, save_image

PRODUCTS_FOLDER = "products"


class AddProductImageUseCase:
    """Загрузить фото и поставить его последним в галерее товара."""

    def __init__(self, products: AdminProductRepository) -> None:
        """Подключить товары."""

        self.products = products

    async def execute(self, product_id: int, file: ImageUpload) -> AdminProductOut:
        """Вернуть товар с новым фото."""

        product = await self.products.lock_by_id(product_id)
        if product is None:
            raise ProductNotFoundError(product_id)

        path = await save_image(file, PRODUCTS_FOLDER)

        last_order = max((image.sort_order for image in product.images), default=-1)
        product.images.append(ProductImage(path=path, sort_order=last_order + 1))

        try:
            product = await self.products.save(product)
        except Exception:
            remove_image(path)
            raise

        return AdminProductOut.from_product(product)
