from app.catalog.admin_reviews_repo import AdminReviewRepository
from app.catalog.admin_schemas import ReviewAdminSchema, ReviewUpdateSchema
from app.catalog.exceptions import ReviewNotFoundError


class UpdateReviewUseCase:
    """Изменить отзыв или скрыть его с сайта."""

    def __init__(self, reviews: AdminReviewRepository) -> None:
        """Подключить отзывы."""

        self.reviews = reviews

    async def execute(self, review_id: int, payload: ReviewUpdateSchema) -> ReviewAdminSchema:
        """Вернуть обновлённый отзыв."""

        review = await self.reviews.update(
            review_id,
            author_name=payload.author_name,
            text=payload.text,
            rating=payload.rating,
            is_published=payload.is_published,
        )
        if review is None:
            raise ReviewNotFoundError(review_id)

        return ReviewAdminSchema.model_validate(review)
