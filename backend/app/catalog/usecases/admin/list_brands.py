from app.catalog.admin_brands_repo import AdminBrandRepository
from app.catalog.product_details import BrandSchema


class ListBrandsUseCase:
    """Все бренды."""

    def __init__(self, brands: AdminBrandRepository) -> None:
        """Подключить бренды."""

        self.brands = brands

    async def execute(self) -> list[BrandSchema]:
        """Все бренды."""

        items = await self.brands.list_all()

        return [BrandSchema.model_validate(item) for item in items]
