"""Список обращений в панели управления."""

from app.feedback.admin_repo import AdminFeedbackRepository
from app.feedback.admin_schemas import AdminFeedbackListOut
from app.feedback.models import FeedbackStatus


class ListFeedbackUseCase:
    """Показать страницу обращений."""

    def __init__(self, messages: AdminFeedbackRepository) -> None:
        """Подключить обращения покупателей."""

        self.messages = messages

    async def execute(
        self, message_status: FeedbackStatus | None, limit: int, offset: int
    ) -> AdminFeedbackListOut:
        """Показать обращения с нужным статусом."""

        messages = await self.messages.list_messages(message_status, limit, offset)
        total = await self.messages.count_messages(message_status)

        return AdminFeedbackListOut.from_messages(messages, total)
