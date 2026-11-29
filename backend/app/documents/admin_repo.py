"""Запросы к документам для админки."""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.documents.models import Document


class AdminDocumentRepository:
    """Документы магазина в панели управления."""

    def __init__(self, db: AsyncSession) -> None:
        """Подключить сессию базы."""

        self.db = db

    async def list_all(self) -> list[Document]:
        """Получить список документов."""

        query = select(Document).order_by(Document.id)
        return list(await self.db.scalars(query))

    async def get_by_slug(self, slug: str) -> Document | None:
        """Найти документ по адресу."""

        query = select(Document).where(Document.slug == slug)
        return await self.db.scalar(query)

    async def save(self, document: Document) -> Document:
        """Сохранить изменения документа."""

        await self.db.commit()
        await self.db.refresh(document)

        return document
