from app.catalog.products_repo import ProductRepository
from app.catalog.schemas import SitemapEntrySchema


class GetProductsSitemapUseCase:
    """Адреса всех опубликованных товаров для карты сайта."""

    def __init__(self, products: ProductRepository) -> None:
        """Подключить товары."""

        self.products = products

    async def execute(self) -> list[SitemapEntrySchema]:
        """Адреса всех опубликованных товаров для карты сайта."""

        entries = await self.products.list_published_slugs()

        return [
            SitemapEntrySchema(slug=slug, updated_at=updated_at) for slug, updated_at in entries
        ]
