"""Удаление обращения в панели управления."""

from app.feedback.admin_repo import AdminFeedbackRepository


class DeleteFeedbackUseCase:
    """Удалить обращение."""

    def __init__(self, messages: AdminFeedbackRepository) -> None:
        """Подключить обращения покупателей."""

        self.messages = messages

    async def execute(self, message_id: int) -> None:
        """Удалить обращение по номеру."""

        await self.messages.delete(message_id)
