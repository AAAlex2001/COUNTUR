"""HTTP-маршрут документа для сайта."""

from typing import Annotated

from fastapi import APIRouter, Depends

from app.documents.dependencies import get_document_usecase
from app.documents.schemas import DocumentOut
from app.documents.usecases.get_document import GetDocumentUseCase

router = APIRouter(prefix="/documents", tags=["documents"])


@router.get("/{slug}")
async def get_document(
    slug: str,
    usecase: Annotated[GetDocumentUseCase, Depends(get_document_usecase)],
) -> DocumentOut:
    """Показать документ."""

    return await usecase.execute(slug)
