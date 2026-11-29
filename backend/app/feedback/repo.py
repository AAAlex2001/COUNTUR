"""Запись обращений со страницы контактов."""

from sqlalchemy.ext.asyncio import AsyncSession

from app.feedback.models import FeedbackMessage


class FeedbackRepository:
    """Обращения покупателей."""

    def __init__(self, db: AsyncSession) -> None:
        """Подключить сессию базы."""

        self.db = db

    async def add(self, message: FeedbackMessage) -> None:
        """Сохранить новое обращение."""

        self.db.add(message)
        await self.db.commit()
