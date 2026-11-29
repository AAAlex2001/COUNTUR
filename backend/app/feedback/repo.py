from sqlalchemy.ext.asyncio import AsyncSession

from app.feedback.models import FeedbackMessage


class FeedbackRepository:
    """Обращения покупателей."""

    def __init__(self, db: AsyncSession) -> None:
        """Подключить обращения."""

        self.db = db

    async def add(self, message: FeedbackMessage) -> FeedbackMessage:
        """Создать обращение."""

        self.db.add(message)
        await self.db.commit()
        return message
