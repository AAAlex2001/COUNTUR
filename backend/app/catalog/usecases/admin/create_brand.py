"""Сценарий админки: создать бренд."""

from app.catalog.admin_brands_repo import AdminBrandRepository
from app.catalog.admin_schemas import AdminBrandCreateIn
from app.catalog.models import Brand
from app.catalog.schemas import BrandOut
from app.core.slugs import make_slug


class CreateBrandUseCase:
    """Создать бренд. Без slug он составляется из названия."""

    def __init__(self, brands: AdminBrandRepository) -> None:
        """Подключить бренды."""

        self.brands = brands

    async def execute(self, payload: AdminBrandCreateIn) -> BrandOut:
        """Вернуть сохранённый бренд."""

        slug = payload.slug or make_slug(payload.name)

        brand = await self.brands.add(Brand(slug=slug, name=payload.name))

        return BrandOut.from_brand(brand)
