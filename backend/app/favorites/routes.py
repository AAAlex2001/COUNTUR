"""HTTP-маршруты избранного."""

from typing import Annotated

from fastapi import APIRouter, Depends, Query, status

from app.catalog.schemas import ProductListOut
from app.favorites.dependencies import (
    get_add_favorite_usecase,
    get_favorites_usecase,
    get_remove_favorite_usecase,
)
from app.favorites.usecases.add_favorite import AddFavoriteUseCase
from app.favorites.usecases.get_favorites import GetFavoritesUseCase
from app.favorites.usecases.remove_favorite import RemoveFavoriteUseCase
from app.users.dependencies import CurrentUser

router = APIRouter(prefix="/favorites", tags=["favorites"])


@router.get("")
async def get_favorites(
    user: CurrentUser,
    usecase: Annotated[GetFavoritesUseCase, Depends(get_favorites_usecase)],
    limit: Annotated[int, Query(ge=1, le=200)] = 100,
    offset: Annotated[int, Query(ge=0)] = 0,
) -> ProductListOut:
    """Показать избранное."""

    return await usecase.execute(user.id, limit, offset)


@router.put("/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
async def add_favorite(
    product_id: int,
    user: CurrentUser,
    usecase: Annotated[AddFavoriteUseCase, Depends(get_add_favorite_usecase)],
) -> None:
    """Добавить товар в избранное."""

    await usecase.execute(user.id, product_id)


@router.delete("/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
async def remove_favorite(
    product_id: int,
    user: CurrentUser,
    usecase: Annotated[RemoveFavoriteUseCase, Depends(get_remove_favorite_usecase)],
) -> None:
    """Убрать товар из избранного."""

    await usecase.execute(user.id, product_id)
