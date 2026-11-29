"""Покупатели в панели управления: список, карточка, заказы, избранное и корзина."""

from typing import Annotated

from fastapi import APIRouter, Depends, Query

from app.admin.dependencies import require_admin
from app.cart.admin_schemas import AdminCartPageOut
from app.catalog.schemas import ProductListOut
from app.orders.admin_schemas import AdminOrderListOut
from app.users.admin_dependencies import (
    get_user_cart_usecase,
    get_list_user_favorites_usecase,
    get_list_user_orders_usecase,
    get_list_users_usecase,
    get_user_usecase,
)
from app.users.admin_schemas import AdminUserListOut
from app.users.schemas import UserOut
from app.users.usecases.admin.get_user import GetUserUseCase
from app.users.usecases.admin.get_user_cart import GetUserCartUseCase
from app.users.usecases.admin.list_user_favorites import ListUserFavoritesUseCase
from app.users.usecases.admin.list_user_orders import ListUserOrdersUseCase
from app.users.usecases.admin.list_users import ListUsersUseCase

router = APIRouter(
    prefix="/admin/users",
    tags=["admin: users"],
    dependencies=[Depends(require_admin)],
)


@router.get("")
async def list_users(
    usecase: Annotated[ListUsersUseCase, Depends(get_list_users_usecase)],
    q: Annotated[str | None, Query(max_length=100, description="Поиск по имени и email")] = None,
    limit: Annotated[int, Query(ge=1, le=200)] = 50,
    offset: Annotated[int, Query(ge=0)] = 0,
) -> AdminUserListOut:
    """Показать покупателей."""

    return await usecase.execute(q, limit, offset)


@router.get("/{user_id}")
async def get_user(
    user_id: int,
    usecase: Annotated[GetUserUseCase, Depends(get_user_usecase)],
) -> UserOut:
    """Показать покупателя."""

    return await usecase.execute(user_id)


@router.get("/{user_id}/orders")
async def list_user_orders(
    user_id: int,
    usecase: Annotated[ListUserOrdersUseCase, Depends(get_list_user_orders_usecase)],
    limit: Annotated[int, Query(ge=1, le=50)] = 10,
    offset: Annotated[int, Query(ge=0)] = 0,
) -> AdminOrderListOut:
    """Показать заказы покупателя."""

    return await usecase.execute(user_id, limit, offset)


@router.get("/{user_id}/favorites")
async def list_user_favorites(
    user_id: int,
    usecase: Annotated[ListUserFavoritesUseCase, Depends(get_list_user_favorites_usecase)],
    limit: Annotated[int, Query(ge=1, le=50)] = 10,
    offset: Annotated[int, Query(ge=0)] = 0,
) -> ProductListOut:
    """Показать избранное покупателя."""

    return await usecase.execute(user_id, limit, offset)


@router.get("/{user_id}/cart")
async def list_user_cart(
    user_id: int,
    usecase: Annotated[GetUserCartUseCase, Depends(get_user_cart_usecase)],
    limit: Annotated[int, Query(ge=1, le=50)] = 10,
    offset: Annotated[int, Query(ge=0)] = 0,
) -> AdminCartPageOut:
    """Показать корзину покупателя."""

    return await usecase.execute(user_id, limit, offset)
