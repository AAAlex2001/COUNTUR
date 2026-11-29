"""Сборка сценария документа для сайта."""

from app.core.database import DatabaseSession
from app.documents.repo import DocumentRepository
from app.documents.usecases.get_document import GetDocumentUseCase


def get_document_usecase(db: DatabaseSession) -> GetDocumentUseCase:
    """Показать документ."""

    return GetDocumentUseCase(documents=DocumentRepository(db))
