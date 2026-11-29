"""Обращения покупателей в панели управления."""

from sqlalchemy import delete, func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.feedback.models import FeedbackMessage, FeedbackStatus


class AdminFeedbackRepository:
    """Чтение, ответ и удаление обращений."""

    def __init__(self, db: AsyncSession) -> None:
        """Подключить сессию базы."""

        self.db = db

    async def list_messages(
        self, status: FeedbackStatus | None, limit: int, offset: int
    ) -> list[FeedbackMessage]:
        """Получить страницу обращений, новые сверху."""

        query = select(FeedbackMessage)
        if status is not None:
            query = query.where(FeedbackMessage.status == status)

        query = (
            query.order_by(FeedbackMessage.created_at.desc(), FeedbackMessage.id.desc())
            .limit(limit)
            .offset(offset)
        )
        return list(await self.db.scalars(query))

    async def count_messages(self, status: FeedbackStatus | None) -> int:
        """Посчитать обращения."""

        query = select(func.count()).select_from(FeedbackMessage)
        if status is not None:
            query = query.where(FeedbackMessage.status == status)
        return await self.db.scalar(query) or 0

    async def get_by_id(self, message_id: int) -> FeedbackMessage | None:
        """Найти обращение."""

        return await self.db.get(FeedbackMessage, message_id)

    async def delete(self, message_id: int) -> None:
        """Удалить обращение."""

        query = delete(FeedbackMessage).where(FeedbackMessage.id == message_id)
        await self.db.execute(query)
        await self.db.commit()

    async def save(self, message: FeedbackMessage) -> None:
        """Сохранить изменения обращения."""

        await self.db.commit()
