"""Сценарий админки: удалить отзыв."""

from app.catalog.admin_reviews_repo import AdminReviewRepository
from app.catalog.exceptions import ReviewNotFoundError


class DeleteReviewUseCase:
    """Удаление отзыва."""

    def __init__(self, reviews: AdminReviewRepository) -> None:
        """Подключить отзывы."""

        self.reviews = reviews

    async def execute(self, review_id: int) -> None:
        """Удалить отзыв и, если он был виден, пересчитать рейтинг товара."""

        product = await self.reviews.lock_product_of_review(review_id)
        if product is None:
            raise ReviewNotFoundError(review_id)

        review = await self.reviews.get_by_id(review_id)
        if review is None:
            raise ReviewNotFoundError(review_id)

        await self.reviews.delete(review)
        if review.is_published:
            await self.reviews.update_product_rating(product)
        await self.reviews.save()
