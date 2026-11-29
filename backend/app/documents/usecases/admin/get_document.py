"""Сценарий открытия документа в админке."""

from app.documents.admin_repo import AdminDocumentRepository
from app.documents.exceptions import DocumentNotFoundError
from app.documents.schemas import DocumentOut


class GetDocumentUseCase:
    """Документ для редактирования."""

    def __init__(self, documents: AdminDocumentRepository) -> None:
        """Подключить документы магазина."""

        self.documents = documents

    async def execute(self, slug: str) -> DocumentOut:
        """Открыть документ по адресу его страницы."""

        document = await self.documents.get_by_slug(slug)
        if document is None:
            raise DocumentNotFoundError(slug)

        return DocumentOut.from_document(document)
