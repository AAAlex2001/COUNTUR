from app.feedback.models import FeedbackMessage
from app.feedback.repo import FeedbackRepository
from app.feedback.schemas import FeedbackCreatedSchema, FeedbackCreateSchema


class CreateFeedbackUseCase:
    """Приём обращения покупателя."""

    def __init__(self, messages: FeedbackRepository) -> None:
        """Подключить обращения."""

        self.messages = messages

    async def execute(self, payload: FeedbackCreateSchema) -> FeedbackCreatedSchema:
        """Создать обращение покупателя."""

        message = FeedbackMessage(
            name=payload.name,
            email=payload.email.lower(),
            subject=payload.subject,
            message=payload.message,
        )
        message = await self.messages.add(message)

        return FeedbackCreatedSchema.model_validate(message)
