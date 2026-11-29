"""Модерация отзывов в админке и пересчёт рейтинга товара."""

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import lazyload

from app.catalog.models import Product, Review


class AdminReviewRepository:
    """Управление отзывами."""

    def __init__(self, db: AsyncSession) -> None:
        """Подключить базу данных."""

        self.db = db

    async def list_for_product(self, product_id: int, limit: int, offset: int) -> list[Review]:
        """Получить отзывы товара."""

        query = (
            select(Review)
            .where(Review.product_id == product_id)
            .order_by(Review.created_at.desc(), Review.id.desc())
            .limit(limit)
            .offset(offset)
        )
        return list(await self.db.scalars(query))

    async def count_for_product(self, product_id: int) -> int:
        """Посчитать отзывы товара."""

        query = select(func.count()).select_from(Review).where(Review.product_id == product_id)
        return await self.db.scalar(query) or 0

    async def lock_product_of_review(self, review_id: int) -> Product | None:
        """Найти товар отзыва и заблокировать его строку до конца транзакции.

        Без блокировки две одновременные правки отзывов одного товара посчитают
        средний рейтинг каждая по своим данным, и вторая запись затрёт первую.
        """

        query = (
            select(Product)
            .join(Review)
            .where(Review.id == review_id)
            .options(lazyload("*"))
            .with_for_update(of=Product)
        )
        return await self.db.scalar(query)

    async def get_by_id(self, review_id: int) -> Review | None:
        """Найти отзыв."""

        return await self.db.get(Review, review_id)

    async def delete(self, review: Review) -> None:
        """Удалить отзыв. Изменение записывается вместе с рейтингом в save()."""

        await self.db.delete(review)

    async def update_product_rating(self, product: Product) -> None:
        """Пересчитать среднюю оценку и число видимых отзывов товара."""

        query = select(func.avg(Review.rating), func.count()).where(
            Review.product_id == product.id,
            Review.is_published.is_(True),
        )
        result = await self.db.execute(query)
        average, count = result.one()

        product.reviews_count = count
        product.rating = None if average is None else round(average, 1)

    async def save(self) -> None:
        """Записать изменения отзыва и рейтинга товара."""

        await self.db.commit()
