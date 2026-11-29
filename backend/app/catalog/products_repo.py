"""Чтение товаров витрины: каталог, страница товара, выбор товаров другими фичами."""

from dataclasses import dataclass, field
from datetime import datetime
from decimal import Decimal

from sqlalchemy import Select, func, or_, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import aliased

from app.catalog.models import (
    Availability,
    Brand,
    Category,
    Product,
    ProductSpec,
    PublicationStatus,
)

PRODUCT_SORTS = {
    "popular": [
        Product.sort_order,
        Product.is_hit.desc(),
        Product.reviews_count.desc(),
        Product.name,
    ],
    "price_asc": [Product.price, Product.name],
    "price_desc": [Product.price.desc(), Product.name],
    "name_asc": [Product.name],
    "name_desc": [Product.name.desc()],
}


@dataclass(frozen=True)
class ProductFilters:
    """Условия отбора товаров в каталоге. Пустое значение — фильтр не применяется."""

    search: str | None = None
    category_slugs: list[str] = field(default_factory=list)
    brand_slugs: list[str] = field(default_factory=list)
    in_stock: bool = False
    featured: bool = False
    price_min: Decimal | None = None
    price_max: Decimal | None = None
    specs: dict[int, list[str]] = field(default_factory=dict)


def filter_products(query: Select, filters: ProductFilters) -> Select:
    """Оставить в запросе опубликованные товары, подходящие под фильтры каталога."""

    query = query.where(Product.status == PublicationStatus.PUBLISHED)

    if filters.search:
        query = query.where(Product.name.icontains(filters.search, autoescape=True))

    if filters.category_slugs:
        query = query.join(Category).where(Category.slug.in_(filters.category_slugs))
    if filters.brand_slugs:
        query = query.join(Brand).where(Brand.slug.in_(filters.brand_slugs))

    if filters.in_stock:
        query = query.where(Product.availability == Availability.IN_STOCK)
    if filters.featured:
        query = query.where(or_(Product.is_hit.is_(True), Product.old_price.is_not(None)))
    if filters.price_min is not None:
        query = query.where(Product.price >= filters.price_min)
    if filters.price_max is not None:
        query = query.where(Product.price <= filters.price_max)

    for attribute_id, values in filters.specs.items():
        spec = aliased(ProductSpec)
        query = query.join(spec, spec.product_id == Product.id)
        query = query.where(spec.attribute_id == attribute_id, spec.value.in_(values))

    return query


class ProductRepository:
    """Товары витрины."""

    def __init__(self, db: AsyncSession) -> None:
        """Подключить базу данных."""

        self.db = db

    async def list_published(
        self, filters: ProductFilters, sort: str, limit: int, offset: int
    ) -> list[Product]:
        """Получить страницу каталога."""

        query = (
            filter_products(select(Product), filters)
            .order_by(*PRODUCT_SORTS[sort], Product.id)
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
        return await self.db.scalar(query)

    async def get_published_by_id(self, product_id: int) -> Product | None:
        """Найти опубликованный товар по id."""

        query = select(Product).where(
            Product.id == product_id, Product.status == PublicationStatus.PUBLISHED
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
