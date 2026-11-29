"""Варианты для панели фильтров каталога: цены, бренды, значения характеристик."""

import re
from decimal import Decimal

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.catalog.models import Attribute, Brand, Product, ProductSpec, PublicationStatus


def natural_key(value: str) -> list[int | str]:
    """Ключ сортировки, при котором «8 ГБ» идёт раньше «16 ГБ»."""

    key: list[int | str] = []

    for part in re.split(r"(\d+)", value.casefold()):
        if part.isdecimal():
            key.append(int(part))
        else:
            key.append(part)

    return key


class CatalogFilterRepository:
    """Варианты фильтров опубликованных товаров."""

    def __init__(self, db: AsyncSession) -> None:
        """Подключить базу данных."""

        self.db = db

    async def price_bounds(self, category_id: int | None) -> tuple[Decimal | None, Decimal | None]:
        """Самая низкая и самая высокая цена среди опубликованных товаров."""

        query = select(func.min(Product.price), func.max(Product.price)).where(
            Product.status == PublicationStatus.PUBLISHED
        )
        if category_id is not None:
            query = query.where(Product.category_id == category_id)

        result = await self.db.execute(query)
        price_min, price_max = result.one()

        return price_min, price_max

    async def list_brands(self, category_id: int | None) -> list[Brand]:
        """Бренды, у которых есть опубликованные товары, по алфавиту."""

        query = (
            select(Brand)
            .join(Product, Product.brand_id == Brand.id)
            .where(Product.status == PublicationStatus.PUBLISHED)
            .distinct()
            .order_by(Brand.name)
        )
        if category_id is not None:
            query = query.where(Product.category_id == category_id)

        return list(await self.db.scalars(query))

    async def list_spec_values(self, category_id: int) -> dict[int, list[str]]:
        """Значения фильтруемых характеристик опубликованных товаров категории.

        Возвращает {id параметра: значения}, значения отсортированы «по-человечески».
        """

        query = (
            select(ProductSpec.attribute_id, ProductSpec.value)
            .join(Product, Product.id == ProductSpec.product_id)
            .join(Attribute, Attribute.id == ProductSpec.attribute_id)
            .where(
                Product.status == PublicationStatus.PUBLISHED,
                Product.category_id == category_id,
                Attribute.is_filterable.is_(True),
            )
            .distinct()
        )
        result = await self.db.execute(query)

        values: dict[int, list[str]] = {}
        for attribute_id, value in result.all():
            values.setdefault(attribute_id, []).append(value)

        return {
            attribute_id: sorted(items, key=natural_key) for attribute_id, items in values.items()
        }
