"""Схемы документов магазина."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from app.documents.models import Document


class DocumentOut(BaseModel):
    """Документ магазина целиком."""

    model_config = ConfigDict(from_attributes=True)

    slug: str = Field(..., description="Адрес страницы, он же идентификатор")
    title: str = Field(..., description="Заголовок")
    description: str = Field(..., description="Подзаголовок под названием")
    content: str = Field(..., description="Текст документа в HTML")
    updated_at: datetime = Field(..., description="Дата редакции")

    @classmethod
    def from_document(cls, document: Document) -> "DocumentOut":
        """Собрать документ для ответа."""

        return cls.model_validate(document, from_attributes=True)
