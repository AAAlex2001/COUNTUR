from app.catalog.admin_brands_repo import AdminBrandRepository
from app.catalog.admin_categories_repo import AdminCategoryRepository
from app.catalog.admin_products_repo import AdminProductRepository
from app.catalog.admin_schemas import ProductAdminSchema, ProductUpdateSchema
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


def update_description(product: Product, payload: ProductUpdateSchema) -> None:
    """Обновить описание товара."""

    if payload.name is not None:
        product.name = payload.name
    if "short_description" in payload.model_fields_set:
        product.short_description = payload.short_description
    if "description" in payload.model_fields_set:
        product.description = payload.description
    if payload.highlights is not None:
        product.highlights = payload.highlights


def update_sale_terms(product: Product, payload: ProductUpdateSchema) -> None:
    """Обновить цену и наличие."""

    if payload.price is not None:
        product.price = payload.price
    if "old_price" in payload.model_fields_set:
        product.old_price = payload.old_price
    if "stock_quantity" in payload.model_fields_set:
        product.stock_quantity = payload.stock_quantity
    if payload.availability is not None:
        product.availability = payload.availability

    product.availability = availability_for_stock(
        product.stock_quantity, Availability(product.availability)
    )
    validate_prices(product.price, product.old_price)


class UpdateProductUseCase:
    """Редактирование товара."""

    def __init__(
        self,
        products: AdminProductRepository,
        categories: AdminCategoryRepository,
        brands: AdminBrandRepository,
    ) -> None:
        """Подключить каталог."""

        self.products = products
        self.categories = categories
        self.brands = brands

    async def execute(self, product_id: int, payload: ProductUpdateSchema) -> ProductAdminSchema:
        """Сохранить изменения товара."""

        product = await self.products.lock_by_id(product_id)
        if product is None:
            raise ProductNotFoundError(product_id)

        validate_required_fields(payload)
        await self.update_category(product, payload)
        await self.update_identifiers(product, payload)
        update_description(product, payload)
        update_sale_terms(product, payload)

        if payload.is_hit is not None:
            product.is_hit = payload.is_hit
        if payload.sort_order is not None:
            product.sort_order = payload.sort_order
        if payload.status is not None:
            product.status = payload.status
        if product.status == PublicationStatus.PUBLISHED:
            validate_publishable(product)

        product = await self.products.save(product)

        return ProductAdminSchema.model_validate(product)

    async def update_category(self, product: Product, payload: ProductUpdateSchema) -> None:
        """Применить характеристики категории."""

        category_id = product.category_id if payload.category_id is None else payload.category_id
        if category_id == product.category_id and payload.specs is None:
            return

        category = await self.categories.get_by_id(category_id)
        if category is None:
            raise InvalidProductCategoryError(category_id)

        values = validate_specs(category, payload.specs or [])
        product.category_id = category_id
        apply_specs(product, values)

    async def update_identifiers(self, product: Product, payload: ProductUpdateSchema) -> None:
        """Обновить артикул, бренд и адрес."""

        if "brand_name" in payload.model_fields_set:
            brand = (
                await self.brands.get_or_create(payload.brand_name) if payload.brand_name else None
            )
            product.brand_id = brand.id if brand else None
        if payload.slug is not None:
            await self.products.change_slug(product, payload.slug)

        if "sku" in payload.model_fields_set:
            product.sku = payload.sku
