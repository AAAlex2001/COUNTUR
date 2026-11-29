"""Схемы обращений с формы контактов."""

from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field

from app.feedback.models import FeedbackMessage


class FeedbackCreateIn(BaseModel):
    """Обращение с формы контактов. Без согласия на обработку данных не принимается."""

    model_config = ConfigDict(str_strip_whitespace=True)

    name: str = Field(..., min_length=2, max_length=150, description="Как обращаться")
    email: EmailStr = Field(..., max_length=254, description="Куда ответить")
    subject: str = Field(..., min_length=2, max_length=200, description="Тема")
    message: str = Field(..., min_length=10, max_length=5000, description="Текст обращения")
    consent: Literal[True] = Field(..., description="Согласие на обработку данных")


class FeedbackCreatedOut(BaseModel):
    """Номер принятого обращения."""

    id: int = Field(..., description="Номер обращения")

    @classmethod
    def from_message(cls, message: FeedbackMessage) -> "FeedbackCreatedOut":
        """Собрать номер принятого обращения."""

        return cls.model_validate(message, from_attributes=True)
