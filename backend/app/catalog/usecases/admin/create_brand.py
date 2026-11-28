from app.catalog.admin_brands_repo import AdminBrandRepository
from app.catalog.admin_schemas import BrandCreateSchema
from app.catalog.models import Brand
from app.catalog.product_details import BrandSchema
from app.core.slugs import make_slug


class CreateBrandUseCase:
    """Создать бренд. Без slug он составляется из названия."""

    def __init__(self, brands: AdminBrandRepository) -> None:
        """Подключить бренды."""

        self.brands = brands

    async def execute(self, payload: BrandCreateSchema) -> BrandSchema:
        """Вернуть сохранённый бренд."""

        slug = payload.slug or make_slug(payload.name)

        brand = await self.brands.add(Brand(slug=slug, name=payload.name))

        return BrandSchema.model_validate(brand)
