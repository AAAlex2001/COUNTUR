"""Сценарий витрины: адреса товаров для карты сайта."""

from app.catalog.products_repo import ProductRepository
from app.catalog.schemas import SitemapEntryOut


class GetProductsSitemapUseCase:
    """Адреса всех опубликованных товаров для карты сайта."""

    def __init__(self, products: ProductRepository) -> None:
        """Подключить товары."""

        self.products = products

    async def execute(self) -> list[SitemapEntryOut]:
        """Адреса всех опубликованных товаров для карты сайта."""

        entries = await self.products.list_published_slugs()

        return [SitemapEntryOut.from_entry(slug, updated_at) for slug, updated_at in entries]
