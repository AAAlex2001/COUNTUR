from app.feedback.admin_repo import AdminFeedbackRepository
from app.feedback.admin_schemas import FeedbackListSchema, FeedbackSchema
from app.feedback.models import FeedbackStatus


class ListFeedbackUseCase:
    """Показать обращения."""

    def __init__(self, messages: AdminFeedbackRepository) -> None:
        """Подключить обращения покупателей."""

        self.messages = messages

    async def execute(
        self, message_status: FeedbackStatus | None, limit: int, offset: int
    ) -> FeedbackListSchema:
        """Показать обращения."""

        items = await self.messages.list_messages(message_status, limit, offset)
        total = await self.messages.count_messages(message_status)

        return FeedbackListSchema(
            messages=[FeedbackSchema.model_validate(item) for item in items],
            total=total,
        )
