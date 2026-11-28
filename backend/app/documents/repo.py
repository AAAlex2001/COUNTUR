from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.documents.models import Document


class DocumentRepository:
    """Документы магазина."""

    def __init__(self, db: AsyncSession) -> None:
        """Подключить сессию базы."""

        self.db = db

    async def get_by_slug(self, slug: str) -> Document | None:
        """Найти документ по адресу."""

        return await self.db.scalar(select(Document).where(Document.slug == slug))
