from sqlalchemy import func, select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.catalog.exceptions import SkuAlreadyTakenError
from app.catalog.filters import AdminProductFilters
from app.catalog.models import Product
from app.core.slugs import save_slug, violates_constraint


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
            select(Product)
            .where(*filters.conditions())
            .order_by(Product.sort_order, Product.name, Product.id)
            .limit(limit)
            .offset(offset)
        )
        return list(await self.db.scalars(query))

    async def count_all(self, filters: AdminProductFilters) -> int:
        """Посчитать товары для админки."""

        query = select(func.count()).select_from(Product).where(*filters.conditions())
        return await self.db.scalar(query) or 0

    async def get_by_id(self, product_id: int) -> Product | None:
        """Товар по идентификатору для админки, черновики тоже."""

        return await self.db.get(Product, product_id)

    async def lock_by_id(self, product_id: int) -> Product | None:
        """Открыть товар для изменения."""

        return await self.db.get(Product, product_id, with_for_update=True, populate_existing=True)

    async def change_slug(self, product: Product, wanted: str) -> None:
        """Изменить адрес."""

        await save_slug(self.db, product, wanted)

    async def add(self, product: Product) -> Product:
        """Добавить товар."""

        try:
            await save_slug(self.db, product, product.slug)
        except IntegrityError as error:
            if violates_constraint(error, "products_sku_key"):
                raise SkuAlreadyTakenError() from error
            raise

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
