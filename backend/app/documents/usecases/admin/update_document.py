"""Сценарий сохранения редакции документа."""

from app.documents.admin_repo import AdminDocumentRepository
from app.documents.admin_schemas import AdminDocumentUpdateIn
from app.documents.content import sanitize_content
from app.documents.exceptions import DocumentNotFoundError
from app.documents.schemas import DocumentOut


class UpdateDocumentUseCase:
    """Редактирование документа."""

    def __init__(self, documents: AdminDocumentRepository) -> None:
        """Подключить документы магазина."""

        self.documents = documents

    async def execute(self, slug: str, payload: AdminDocumentUpdateIn) -> DocumentOut:
        """Сохранить документ магазина."""

        document = await self.documents.get_by_slug(slug)
        if document is None:
            raise DocumentNotFoundError(slug)

        document.title = payload.title
        document.description = payload.description
        document.content = sanitize_content(payload.content)

        document = await self.documents.save(document)

        return DocumentOut.from_document(document)
