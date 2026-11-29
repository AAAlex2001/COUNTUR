"""Сценарий админки: список брендов."""

from app.catalog.admin_brands_repo import AdminBrandRepository
from app.catalog.schemas import BrandOut


class ListBrandsUseCase:
    """Все бренды."""

    def __init__(self, brands: AdminBrandRepository) -> None:
        """Подключить бренды."""

        self.brands = brands

    async def execute(self) -> list[BrandOut]:
        """Все бренды."""

        items = await self.brands.list_all()

        return [BrandOut.from_brand(item) for item in items]
