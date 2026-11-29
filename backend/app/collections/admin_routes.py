"""HTTP-маршруты подборок в админке."""

from typing import Annotated

from fastapi import APIRouter, Depends, status

from app.admin.dependencies import require_admin
from app.collections.admin_dependencies import (
    get_collection_usecase,
    get_create_collection_usecase,
    get_delete_collection_usecase,
    get_list_collections_usecase,
    get_update_collection_usecase,
)
from app.collections.admin_schemas import (
    AdminCollectionCreateIn,
    AdminCollectionOut,
    AdminCollectionUpdateIn,
)
from app.collections.usecases.admin.create_collection import CreateCollectionUseCase
from app.collections.usecases.admin.delete_collection import DeleteCollectionUseCase
from app.collections.usecases.admin.get_collection import GetCollectionUseCase
from app.collections.usecases.admin.list_collections import ListCollectionsUseCase
from app.collections.usecases.admin.update_collection import UpdateCollectionUseCase

router = APIRouter(
    prefix="/admin/collections",
    tags=["admin: collections"],
    dependencies=[Depends(require_admin)],
)


@router.get("")
async def list_collections(
    usecase: Annotated[ListCollectionsUseCase, Depends(get_list_collections_usecase)],
) -> list[AdminCollectionOut]:
    """Все подборки, включая выключенные."""

    return await usecase.execute()


@router.get("/{collection_id}")
async def get_collection(
    collection_id: int,
    usecase: Annotated[GetCollectionUseCase, Depends(get_collection_usecase)],
) -> AdminCollectionOut:
    """Подборка для редактирования."""

    return await usecase.execute(collection_id)


@router.post("", status_code=status.HTTP_201_CREATED)
async def create_collection(
    payload: AdminCollectionCreateIn,
    usecase: Annotated[CreateCollectionUseCase, Depends(get_create_collection_usecase)],
) -> AdminCollectionOut:
    """Создание подборки."""

    return await usecase.execute(payload)


@router.patch("/{collection_id}")
async def update_collection(
    payload: AdminCollectionUpdateIn,
    collection_id: int,
    usecase: Annotated[UpdateCollectionUseCase, Depends(get_update_collection_usecase)],
) -> AdminCollectionOut:
    """Частичное обновление подборки и её состава."""

    return await usecase.execute(collection_id, payload)


@router.delete("/{collection_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_collection(
    collection_id: int,
    usecase: Annotated[DeleteCollectionUseCase, Depends(get_delete_collection_usecase)],
) -> None:
    """Удаление подборки."""

    await usecase.execute(collection_id)
