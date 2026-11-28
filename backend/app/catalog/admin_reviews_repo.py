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

    async def get_product_for_review(self, review_id: int) -> Product | None:
        """Получить товар для модерации отзыва."""

        query = select(Product).join(Review).where(Review.id == review_id).options(lazyload("*"))
        return await self.db.scalar(query.with_for_update(of=Product))

    async def update(
        self,
        review_id: int,
        author_name: str | None,
        text: str | None,
        rating: int | None,
        is_published: bool | None,
    ) -> Review | None:
        """Сохранить изменения отзыва и его оценку."""

        product = await self.get_product_for_review(review_id)
        if product is None:
            return None

        review = await self.db.get(Review, review_id)
        if review is None:
            return None

        previous_rating = review.published_rating
        if author_name is not None:
            review.author_name = author_name
        if text is not None:
            review.text = text
        if rating is not None:
            review.rating = rating
        if is_published is not None:
            review.is_published = is_published

        if review.published_rating != previous_rating:
            await self.update_product_rating(product)

        await self.db.commit()
        return review

    async def delete(self, review_id: int) -> bool:
        """Удалить отзыв и его оценку."""

        product = await self.get_product_for_review(review_id)
        if product is None:
            return False

        review = await self.db.get(Review, review_id)
        if review is None:
            return False

        await self.db.delete(review)
        if review.is_published:
            await self.update_product_rating(product)

        await self.db.commit()
        return True

    async def update_product_rating(self, product: Product) -> None:
        """Обновить среднюю оценку и число видимых отзывов."""

        published = select(func.avg(Review.rating), func.count()).where(
            Review.product_id == product.id,
            Review.is_published.is_(True),
        )
        average, count = (await self.db.execute(published)).one()

        product.reviews_count = count
        product.rating = round(average, 1) if average is not None else None
