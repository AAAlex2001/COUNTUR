"""Управление брендами в админке."""

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.catalog.models import Brand
from app.core.slugs import free_slug, make_slug


class AdminBrandRepository:
    """Управление брендами."""

    def __init__(self, db: AsyncSession) -> None:
        """Подключить базу данных."""

        self.db = db

    async def list_all(self) -> list[Brand]:
        """Все бренды по алфавиту."""

        query = select(Brand).order_by(Brand.name)
        return list(await self.db.scalars(query))

    async def get_by_id(self, brand_id: int) -> Brand | None:
        """Найти бренд."""

        return await self.db.get(Brand, brand_id)

    async def get_or_create(self, name: str) -> Brand:
        """Найти бренд по названию без учёта регистра или добавить новый."""

        name = name.strip()
        query = (
            select(Brand)
            .where(func.lower(Brand.name) == name.lower())
            .order_by(Brand.id)
            .limit(1)
        )
        brand = await self.db.scalar(query)
        if brand is not None:
            return brand

        brand = Brand(name=name)
        brand.slug = await free_slug(self.db, brand, make_slug(name))
        self.db.add(brand)
        await self.db.flush()

        return brand

    async def change_slug(self, brand: Brand, wanted: str) -> None:
        """Поставить бренду свободный адрес."""

        brand.slug = await free_slug(self.db, brand, wanted)

    async def add(self, brand: Brand) -> Brand:
        """Сохранить новый бренд со свободным адресом."""

        brand.slug = await free_slug(self.db, brand, brand.slug)
        self.db.add(brand)
        await self.db.commit()

        return brand

    async def save(self, brand: Brand) -> Brand:
        """Сохранить изменения существующего бренда."""

        await self.db.commit()

        return brand

    async def delete(self, brand: Brand) -> None:
        """Удалить бренд. У его товаров бренд становится пустым."""

        await self.db.delete(brand)
        await self.db.commit()
