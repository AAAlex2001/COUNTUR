from sqlalchemy import func, select
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.ext.asyncio import AsyncSession

from app.catalog.models import Brand
from app.core.slugs import make_slug, save_slug, numbered_slug


class AdminBrandRepository:
    """Управление брендами."""

    def __init__(self, db: AsyncSession) -> None:
        """Подключить базу данных."""

        self.db = db

    async def list_all(self) -> list[Brand]:
        """Все бренды по алфавиту."""

        stmt = select(Brand).order_by(Brand.name)
        return list(await self.db.scalars(stmt))

    async def get_by_id(self, brand_id: int) -> Brand | None:
        """Найти бренд."""

        return await self.db.get(Brand, brand_id)

    async def get_or_create(self, name: str) -> Brand:
        """Найти или добавить бренд."""

        name = name.strip()
        by_name = select(Brand).where(func.lower(Brand.name) == name.lower()).order_by(Brand.id)
        base = make_slug(name)
        number = 1

        while True:
            existing = await self.db.scalar(by_name.limit(1))
            if existing is not None:
                return existing

            slug = numbered_slug(base, Brand.__table__.c.slug.type.length, number)
            query = insert(Brand).values(name=name, slug=slug)
            query = query.on_conflict_do_nothing(index_elements=[Brand.slug]).returning(Brand)
            created = await self.db.scalar(query)
            if created is not None:
                return created
            number += 1

    async def change_slug(self, brand: Brand, wanted: str) -> None:
        """Изменить адрес."""

        await save_slug(self.db, brand, wanted)

    async def add(self, brand: Brand) -> Brand:
        """Сохранить новый бренд."""

        await save_slug(self.db, brand, brand.slug)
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
