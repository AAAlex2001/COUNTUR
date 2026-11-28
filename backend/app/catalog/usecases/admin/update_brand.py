from app.catalog.admin_brands_repo import AdminBrandRepository
from app.catalog.admin_schemas import BrandUpdateSchema
from app.catalog.exceptions import BrandNotFoundError
from app.catalog.product_details import BrandSchema


class UpdateBrandUseCase:
    """Изменить название или адрес бренда."""

    def __init__(self, brands: AdminBrandRepository) -> None:
        """Подключить бренды."""

        self.brands = brands

    async def execute(self, brand_id: int, payload: BrandUpdateSchema) -> BrandSchema:
        """Вернуть обновлённый бренд."""

        brand = await self.brands.get_by_id(brand_id)
        if brand is None:
            raise BrandNotFoundError(brand_id)

        if payload.slug is not None:
            await self.brands.change_slug(brand, payload.slug)
        if payload.name is not None:
            brand.name = payload.name

        brand = await self.brands.save(brand)

        return BrandSchema.model_validate(brand)
