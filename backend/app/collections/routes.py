"""HTTP-маршруты подборок для сайта."""

from typing import Annotated

from fastapi import APIRouter, Depends, Query

from app.collections.dependencies import (
    get_collection_usecase,
    get_collections_usecase,
)
from app.collections.schemas import CollectionOut, Placement
from app.collections.usecases.get_collection import GetCollectionUseCase
from app.collections.usecases.get_collections import GetCollectionsUseCase

router = APIRouter(prefix="/collections", tags=["collections"])


@router.get("")
async def get_collections(
    usecase: Annotated[GetCollectionsUseCase, Depends(get_collections_usecase)],
    placement: Annotated[
        Placement | None, Query(description="Где показывается: home или catalog")
    ] = None,
) -> list[CollectionOut]:
    """Подборки с товарами."""

    return await usecase.execute(placement)


@router.get("/{slug}")
async def get_collection(
    slug: str,
    usecase: Annotated[GetCollectionUseCase, Depends(get_collection_usecase)],
) -> CollectionOut:
    """Одна подборка с товарами."""

    return await usecase.execute(slug)
