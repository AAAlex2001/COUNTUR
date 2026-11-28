from app.documents.admin_repo import AdminDocumentRepository
from app.documents.schemas import DocumentSchema


class ListDocumentsUseCase:
    """Показать документы."""

    def __init__(self, documents: AdminDocumentRepository) -> None:
        """Подключить документы магазина."""

        self.documents = documents

    async def execute(self) -> list[DocumentSchema]:
        """Показать документы."""

        items = await self.documents.list_all()

        return [DocumentSchema.model_validate(item) for item in items]
