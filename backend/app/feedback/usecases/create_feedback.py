"""Приём обращения со страницы контактов."""

from app.feedback.models import FeedbackMessage
from app.feedback.repo import FeedbackRepository
from app.feedback.schemas import FeedbackCreatedOut, FeedbackCreateIn


class CreateFeedbackUseCase:
    """Принять обращение покупателя."""

    def __init__(self, messages: FeedbackRepository) -> None:
        """Подключить обращения."""

        self.messages = messages

    async def execute(self, payload: FeedbackCreateIn) -> FeedbackCreatedOut:
        """Сохранить обращение и вернуть его номер."""

        message = FeedbackMessage(
            name=payload.name,
            email=payload.email.lower(),
            subject=payload.subject,
            message=payload.message,
        )
        await self.messages.add(message)

        return FeedbackCreatedOut.from_message(message)
