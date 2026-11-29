"""Сценарий админки: изменить отзыв или скрыть его с сайта."""

from app.catalog.admin_reviews_repo import AdminReviewRepository
from app.catalog.admin_schemas import AdminReviewOut, AdminReviewUpdateIn
from app.catalog.exceptions import ReviewNotFoundError


class UpdateReviewUseCase:
    """Изменить отзыв или скрыть его с сайта."""

    def __init__(self, reviews: AdminReviewRepository) -> None:
        """Подключить отзывы."""

        self.reviews = reviews

    async def execute(self, review_id: int, payload: AdminReviewUpdateIn) -> AdminReviewOut:
        """Сохранить отзыв и, если изменилась видимая оценка, пересчитать рейтинг товара."""

        product = await self.reviews.lock_product_of_review(review_id)
        if product is None:
            raise ReviewNotFoundError(review_id)

        review = await self.reviews.get_by_id(review_id)
        if review is None:
            raise ReviewNotFoundError(review_id)

        previous_rating = review.published_rating
        if payload.author_name is not None:
            review.author_name = payload.author_name
        if payload.text is not None:
            review.text = payload.text
        if payload.rating is not None:
            review.rating = payload.rating
        if payload.is_published is not None:
            review.is_published = payload.is_published

        if review.published_rating != previous_rating:
            await self.reviews.update_product_rating(product)
        await self.reviews.save()

        return AdminReviewOut.from_review(review)
