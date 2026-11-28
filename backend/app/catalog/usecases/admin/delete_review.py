from app.catalog.admin_reviews_repo import AdminReviewRepository
from app.catalog.exceptions import ReviewNotFoundError


class DeleteReviewUseCase:
    """Удаление отзыва."""

    def __init__(self, reviews: AdminReviewRepository) -> None:
        """Подключить отзывы."""

        self.reviews = reviews

    async def execute(self, review_id: int) -> None:
        """Удалить отзыв и обновить рейтинг."""

        deleted = await self.reviews.delete(review_id)
        if not deleted:
            raise ReviewNotFoundError(review_id)
