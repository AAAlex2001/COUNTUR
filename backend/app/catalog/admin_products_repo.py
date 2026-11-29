"""Управление товарами в админке: список с поиском, изменение, удаление."""

from dataclasses import dataclass

from sqlalchemy import Select, func, or_, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.catalog.exceptions import SkuAlreadyTakenError
from app.catalog.models import Product
from app.core.slugs import free_slug, violates_constraint


@dataclass(frozen=True)
class AdminProductFilters:
    """Фильтры администратора каталога."""

    search: str | None
    category_id: int | None
    status: str | None


def filter_products(query: Select, filters: AdminProductFilters) -> Select:
    """Оставить в запросе товары, подходящие под фильтры админки, черновики тоже."""

    if filters.search:
        by_name = Product.name.icontains(filters.search, autoescape=True)
        by_sku = Product.sku.icontains(filters.search, autoescape=True)
        query = query.where(or_(by_name, by_sku))
    if filters.category_id is not None:
        query = query.where(Product.category_id == filters.category_id)
    if filters.status:
        query = query.where(Product.status == filters.status)

    return query


class AdminProductRepository:
    """Управление товарами."""

    def __init__(self, db: AsyncSession) -> None:
        """Подключить базу данных."""

        self.db = db

    async def list_all(
        self, filters: AdminProductFilters, limit: int, offset: int
    ) -> list[Product]:
        """Получить товары для админки."""

        query = (
            filter_products(select(Product), filters)
            .order_by(Product.sort_order, Product.name, Product.id)
            .limit(limit)
            .offset(offset)
        )
        return list(await self.db.scalars(query))

    async def count_all(self, filters: AdminProductFilters) -> int:
        """Посчитать товары для админки."""

        query = filter_products(select(func.count()).select_from(Product), filters)
        return await self.db.scalar(query) or 0

    async def get_by_id(self, product_id: int) -> Product | None:
        """Товар по идентификатору для админки, черновики тоже."""

        return await self.db.get(Product, product_id)

    async def lock_by_id(self, product_id: int) -> Product | None:
        """Найти товар и заблокировать его строку до конца транзакции.

        Блокировка нужна правкам фото и публикации: без неё два запроса одновременно
        проверят «осталось ли фото у опубликованного товара» и оба пройдут проверку.
        """

        return await self.db.get(Product, product_id, with_for_update=True, populate_existing=True)

    async def change_slug(self, product: Product, wanted: str) -> None:
        """Поставить товару свободный адрес."""

        product.slug = await free_slug(self.db, product, wanted)

    async def add(self, product: Product) -> Product:
        """Добавить товар со свободным адресом."""

        product.slug = await free_slug(self.db, product, product.slug)
        self.db.add(product)

        return await self.save(product)

    async def save(self, product: Product) -> Product:
        """Сохранить товар."""

        try:
            await self.db.flush()
        except IntegrityError as error:
            await self.db.rollback()
            if violates_constraint(error, "products_sku_key"):
                raise SkuAlreadyTakenError() from error
            raise

        updated = await self.reload(product.id)
        await self.db.commit()
        return updated

    async def delete(self, product: Product) -> None:
        """Удалить товар и связанные записи."""

        await self.db.delete(product)
        await self.db.commit()

    async def reload(self, product_id: int) -> Product:
        """Загрузить обновлённый товар."""

        query = (
            select(Product)
            .where(Product.id == product_id)
            .execution_options(populate_existing=True)
        )
        result = await self.db.execute(query)

        return result.scalar_one()
