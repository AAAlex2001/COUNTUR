"""Сценарий админки: изменить товар."""

from app.catalog.admin_brands_repo import AdminBrandRepository
from app.catalog.admin_categories_repo import AdminCategoryRepository
from app.catalog.admin_products_repo import AdminProductRepository
from app.catalog.admin_schemas import AdminProductOut, AdminProductUpdateIn
from app.catalog.exceptions import (
    InvalidProductCategoryError,
    ProductNotFoundError,
)
from app.catalog.models import Availability, Product, PublicationStatus
from app.catalog.validators import (
    apply_specs,
    availability_for_stock,
    validate_prices,
    validate_publishable,
    validate_required_fields,
    validate_specs,
)


def copy_changed_fields(product: Product, payload: AdminProductUpdateIn) -> None:
    """Перенести в товар переданные поля.

    Обязательные поля пропускаются, если пришёл None; необязательные можно очистить,
    передав null явно.
    """

    if payload.name is not None:
        product.name = payload.name
    if "sku" in payload.model_fields_set:
        product.sku = payload.sku
    if "short_description" in payload.model_fields_set:
        product.short_description = payload.short_description
    if "description" in payload.model_fields_set:
        product.description = payload.description
    if payload.highlights is not None:
        product.highlights = payload.highlights
    if payload.price is not None:
        product.price = payload.price
    if "old_price" in payload.model_fields_set:
        product.old_price = payload.old_price
    if "stock_quantity" in payload.model_fields_set:
        product.stock_quantity = payload.stock_quantity
    if payload.availability is not None:
        product.availability = payload.availability
    if payload.is_hit is not None:
        product.is_hit = payload.is_hit
    if payload.sort_order is not None:
        product.sort_order = payload.sort_order
    if payload.status is not None:
        product.status = payload.status


class UpdateProductUseCase:
    """Редактирование товара."""

    def __init__(
        self,
        products: AdminProductRepository,
        categories: AdminCategoryRepository,
        brands: AdminBrandRepository,
    ) -> None:
        """Подключить товары, категории, бренды."""

        self.products = products
        self.categories = categories
        self.brands = brands

    async def execute(self, product_id: int, payload: AdminProductUpdateIn) -> AdminProductOut:
        """Сохранить изменения товара."""

        product = await self.products.lock_by_id(product_id)
        if product is None:
            raise ProductNotFoundError(product_id)

        validate_required_fields(payload)

        await self.update_category_specs(product, payload)
        await self.update_brand(product, payload)
        if payload.slug is not None:
            await self.products.change_slug(product, payload.slug)
        copy_changed_fields(product, payload)

        product.availability = availability_for_stock(
            product.stock_quantity, Availability(product.availability)
        )
        validate_prices(product.price, product.old_price)
        if product.status == PublicationStatus.PUBLISHED:
            validate_publishable(product)

        product = await self.products.save(product)

        return AdminProductOut.from_product(product)

    async def update_category_specs(self, product: Product, payload: AdminProductUpdateIn) -> None:
        """Сменить категорию и характеристики. Новая категория без specs очищает характеристики."""

        category_id = product.category_id if payload.category_id is None else payload.category_id
        if category_id == product.category_id and payload.specs is None:
            return

        category = await self.categories.get_by_id(category_id)
        if category is None:
            raise InvalidProductCategoryError(category_id)

        values = validate_specs(category, payload.specs or [])
        product.category_id = category_id
        apply_specs(product, values)

    async def update_brand(self, product: Product, payload: AdminProductUpdateIn) -> None:
        """Поставить бренд по названию. Пустое название убирает бренд."""

        if "brand_name" not in payload.model_fields_set:
            return

        if not payload.brand_name:
            product.brand_id = None
            return

        brand = await self.brands.get_or_create(payload.brand_name)
        product.brand_id = brand.id
