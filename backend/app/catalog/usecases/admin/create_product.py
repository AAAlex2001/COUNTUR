from app.catalog.admin_brands_repo import AdminBrandRepository
from app.catalog.admin_categories_repo import AdminCategoryRepository
from app.catalog.admin_products_repo import AdminProductRepository
from app.catalog.admin_schemas import ProductAdminSchema, ProductCreateSchema
from app.catalog.exceptions import InvalidProductCategoryError
from app.catalog.models import Product, ProductSpec, PublicationStatus
from app.catalog.validators import availability_for_stock, validate_prices, validate_specs
from app.core.slugs import make_slug


class CreateProductUseCase:
    """Создать товар черновиком. Публикация — отдельным изменением статуса."""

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

    async def execute(self, payload: ProductCreateSchema) -> ProductAdminSchema:
        """Создать черновик товара."""

        category = await self.categories.get_by_id(payload.category_id)
        if category is None:
            raise InvalidProductCategoryError(payload.category_id)

        validate_prices(payload.price, payload.old_price)
        spec_values = validate_specs(category, payload.specs)

        brand = await self.brands.get_or_create(payload.brand_name) if payload.brand_name else None
        slug = payload.slug or make_slug(payload.name)

        product = Product(
            slug=slug,
            name=payload.name,
            sku=payload.sku,
            category_id=payload.category_id,
            brand_id=brand.id if brand else None,
            short_description=payload.short_description,
            description=payload.description,
            highlights=payload.highlights,
            price=payload.price,
            old_price=payload.old_price,
            stock_quantity=payload.stock_quantity,
            availability=availability_for_stock(payload.stock_quantity, payload.availability),
            status=PublicationStatus.DRAFT,
            is_hit=payload.is_hit,
            sort_order=payload.sort_order,
            specs=[
                ProductSpec(attribute_id=attribute_id, value=value)
                for attribute_id, value in spec_values.items()
            ],
        )

        product = await self.products.add(product)

        return ProductAdminSchema.model_validate(product)
