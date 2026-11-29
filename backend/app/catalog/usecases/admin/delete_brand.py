"""Сценарий админки: удалить бренд."""

from app.catalog.admin_brands_repo import AdminBrandRepository
from app.catalog.exceptions import BrandNotFoundError


class DeleteBrandUseCase:
    """Удаление бренда."""

    def __init__(self, brands: AdminBrandRepository) -> None:
        """Подключить бренды."""

        self.brands = brands

    async def execute(self, brand_id: int) -> None:
        """Удаление бренда."""

        brand = await self.brands.get_by_id(brand_id)
        if brand is None:
            raise BrandNotFoundError(brand_id)

        await self.brands.delete(brand)
