"""Чтение опубликованных отзывов витрины."""

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.catalog.models import Review


class ReviewRepository:
    """Отзывы витрины."""

    def __init__(self, db: AsyncSession) -> None:
        """Подключить базу данных."""

        self.db = db

    async def list_for_product(self, product_id: int, limit: int, offset: int) -> list[Review]:
        """Получить отзывы товара."""

        query = (
            select(Review)
            .where(Review.product_id == product_id, Review.is_published.is_(True))
            .order_by(Review.created_at.desc(), Review.id.desc())
            .limit(limit)
            .offset(offset)
        )
        return list(await self.db.scalars(query))

    async def count_for_product(self, product_id: int) -> int:
        """Посчитать отзывы товара."""

        query = (
            select(func.count())
            .select_from(Review)
            .where(Review.product_id == product_id, Review.is_published.is_(True))
        )
        return await self.db.scalar(query) or 0
