from app.feedback.admin_repo import AdminFeedbackRepository
from app.feedback.admin_schemas import FeedbackSchema
from app.feedback.exceptions import FeedbackNotFoundError


class GetFeedbackUseCase:
    """Показать обращение."""

    def __init__(self, messages: AdminFeedbackRepository) -> None:
        """Подключить обращения покупателей."""

        self.messages = messages

    async def execute(self, message_id: int) -> FeedbackSchema:
        """Показать обращение."""

        message = await self.messages.get_by_id(message_id)
        if message is None:
            raise FeedbackNotFoundError(message_id)

        return FeedbackSchema.model_validate(message)
