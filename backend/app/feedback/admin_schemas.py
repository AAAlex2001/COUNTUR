"""Схемы обращений в панели управления."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from app.feedback.models import FeedbackMessage, FeedbackStatus


class AdminFeedbackReplyIn(BaseModel):
    """Ответ администратора: уходит письмом на email отправителя."""

    model_config = ConfigDict(str_strip_whitespace=True)

    text: str = Field(..., min_length=2, max_length=5000, description="Текст ответа")


class AdminFeedbackOut(BaseModel):
    """Обращение для админки вместе с ответом, если он уже отправлен."""

    id: int = Field(..., description="Номер обращения")
    name: str = Field(..., description="Имя отправителя")
    email: str = Field(..., description="Email отправителя")
    subject: str = Field(..., description="Тема")
    message: str = Field(..., description="Текст обращения")
    status: FeedbackStatus = Field(..., description="Статус")
    reply: str | None = Field(None, description="Текст ответа")
    answered_at: datetime | None = Field(None, description="Когда отвечено")
    created_at: datetime = Field(..., description="Когда получено")

    @classmethod
    def from_message(cls, message: FeedbackMessage) -> "AdminFeedbackOut":
        """Собрать обращение для админки."""

        return cls.model_validate(message, from_attributes=True)


class AdminFeedbackListOut(BaseModel):
    """Страница обращений в админке."""

    messages: list[AdminFeedbackOut]
    total: int = Field(..., description="Сколько обращений подходит под фильтр")

    @classmethod
    def from_messages(cls, messages: list[FeedbackMessage], total: int) -> "AdminFeedbackListOut":
        """Собрать страницу обращений."""

        return cls(
            messages=[AdminFeedbackOut.from_message(message) for message in messages],
            total=total,
        )
