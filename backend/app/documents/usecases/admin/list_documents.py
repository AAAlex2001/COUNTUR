"""Сценарий списка документов в админке."""

from app.documents.admin_repo import AdminDocumentRepository
from app.documents.schemas import DocumentOut


class ListDocumentsUseCase:
    """Показать документы."""

    def __init__(self, documents: AdminDocumentRepository) -> None:
        """Подключить документы магазина."""

        self.documents = documents

    async def execute(self) -> list[DocumentOut]:
        """Показать документы."""

        documents = await self.documents.list_all()

        return [DocumentOut.from_document(document) for document in documents]
