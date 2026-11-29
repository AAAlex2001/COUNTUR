"""Сборка сценариев документов для админки."""

from app.core.database import DatabaseSession
from app.documents.admin_repo import AdminDocumentRepository
from app.documents.usecases.admin.get_document import GetDocumentUseCase
from app.documents.usecases.admin.list_documents import ListDocumentsUseCase
from app.documents.usecases.admin.update_document import UpdateDocumentUseCase


def get_list_documents_usecase(db: DatabaseSession) -> ListDocumentsUseCase:
    """Показать документы."""

    return ListDocumentsUseCase(documents=AdminDocumentRepository(db))


def get_document_usecase(db: DatabaseSession) -> GetDocumentUseCase:
    """Открыть документ для редактирования."""

    return GetDocumentUseCase(documents=AdminDocumentRepository(db))


def get_update_document_usecase(db: DatabaseSession) -> UpdateDocumentUseCase:
    """Подготовить обновление документа."""

    return UpdateDocumentUseCase(documents=AdminDocumentRepository(db))
