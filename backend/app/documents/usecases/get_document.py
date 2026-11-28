from app.documents.exceptions import DocumentNotFoundError
from app.documents.repo import DocumentRepository
from app.documents.schemas import DocumentSchema


class GetDocumentUseCase:
    """Показать документ."""

    def __init__(self, documents: DocumentRepository) -> None:
        """Подключить документы магазина."""

        self.documents = documents

    async def execute(self, slug: str) -> DocumentSchema:
        """Показать документ."""

        document = await self.documents.get_by_slug(slug)
        if document is None:
            raise DocumentNotFoundError(slug)

        return DocumentSchema.model_validate(document)
