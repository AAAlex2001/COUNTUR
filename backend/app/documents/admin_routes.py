"""HTTP-маршруты документов в админке."""

from typing import Annotated

from fastapi import APIRouter, Depends

from app.admin.dependencies import require_admin
from app.documents.admin_dependencies import (
    get_document_usecase,
    get_list_documents_usecase,
    get_update_document_usecase,
)
from app.documents.admin_schemas import AdminDocumentUpdateIn
from app.documents.schemas import DocumentOut
from app.documents.usecases.admin.get_document import GetDocumentUseCase
from app.documents.usecases.admin.list_documents import ListDocumentsUseCase
from app.documents.usecases.admin.update_document import UpdateDocumentUseCase

router = APIRouter(
    prefix="/admin/documents",
    tags=["admin: documents"],
    dependencies=[Depends(require_admin)],
)


@router.get("")
async def list_documents(
    usecase: Annotated[ListDocumentsUseCase, Depends(get_list_documents_usecase)],
) -> list[DocumentOut]:
    """Показать документы."""

    return await usecase.execute()


@router.get("/{slug}")
async def get_document(
    slug: str,
    usecase: Annotated[GetDocumentUseCase, Depends(get_document_usecase)],
) -> DocumentOut:
    """Показать документ."""

    return await usecase.execute(slug)


@router.put("/{slug}")
async def update_document(
    payload: AdminDocumentUpdateIn,
    slug: str,
    usecase: Annotated[UpdateDocumentUseCase, Depends(get_update_document_usecase)],
) -> DocumentOut:
    """Сохранить редакцию документа."""

    return await usecase.execute(slug, payload)
