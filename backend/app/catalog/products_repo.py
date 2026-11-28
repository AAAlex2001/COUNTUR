from datetime import datetime

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.catalog.filters import PRODUCT_SORTS, ProductFilters, filter_products
from app.catalog.models import Product, PublicationStatus


class ProductRepository:
    """Товары витрины."""

    def __init__(self, db: AsyncSession) -> None:
        """Подключить базу данных."""

        self.db = db

    async def list_published(
        self, filters: ProductFilters, sort: str, limit: int, offset: int
    ) -> list[Product]:
        """Получить страницу каталога."""

        ordering = PRODUCT_SORTS.get(sort, PRODUCT_SORTS["popular"])
        query = (
            filter_products(select(Product), filters)
            .order_by(*ordering, Product.id)
            .limit(limit)
            .offset(offset)
        )
        return list(await self.db.scalars(query))

    async def count_published(self, filters: ProductFilters) -> int:
        """Посчитать товары каталога."""

        query = filter_products(select(func.count()).select_from(Product), filters)
        return await self.db.scalar(query) or 0

    async def list_published_slugs(self) -> list[tuple[str, datetime]]:
        """Получить адреса и даты изменения опубликованных товаров."""

        query = (
            select(Product.slug, Product.updated_at)
            .where(Product.status == PublicationStatus.PUBLISHED)
            .order_by(Product.id)
        )
        result = await self.db.execute(query)

        return [(slug, updated_at) for slug, updated_at in result.all()]

    async def get_published(self, slug: str) -> Product | None:
        """Найти опубликованный товар по адресу."""

        query = select(Product).where(
            Product.slug == slug, Product.status == PublicationStatus.PUBLISHED
        )
        result = await self.db.execute(query)

        return result.scalar_one_or_none()

    async def lock_published_by_id(self, product_id: int) -> Product | None:
        """Получить доступный на витрине товар перед сохранением выбора покупателя."""

        query = (
            select(Product)
            .where(Product.id == product_id, Product.status == PublicationStatus.PUBLISHED)
            .with_for_update()
            .execution_options(populate_existing=True)
        )
        return await self.db.scalar(query)

    async def lock_for_stock(self, product_ids: list[int]) -> dict[int, Product]:
        """Получить товары для списания или возврата остатков."""

        query = (
            select(Product)
            .where(Product.id.in_(product_ids))
            .order_by(Product.id)
            .with_for_update()
            .execution_options(populate_existing=True)
        )
        return {product.id: product for product in await self.db.scalars(query)}

    async def list_by_ids(self, product_ids: list[int]) -> list[Product]:
        """Получить товары по идентификаторам, включая черновики."""

        if not product_ids:
            return []

        query = select(Product).where(Product.id.in_(product_ids))
        return list(await self.db.scalars(query))
