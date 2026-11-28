from typing import Annotated

from fastapi import APIRouter, Depends, Query, status

from app.orders.dependencies import (
    get_create_order_usecase,
    get_list_orders_usecase,
    get_order_usecase,
)
from app.orders.order_details import OrderListSchema, OrderSchema
from app.orders.schemas import OrderCreateSchema
from app.orders.usecases.create_order import CreateOrderUseCase
from app.orders.usecases.get_order import GetOrderUseCase
from app.orders.usecases.list_orders import ListOrdersUseCase
from app.users.dependencies import CurrentUser

router = APIRouter(prefix="/orders", tags=["orders"])


@router.post("", status_code=status.HTTP_201_CREATED)
async def create_order(
    payload: OrderCreateSchema,
    user: CurrentUser,
    usecase: Annotated[CreateOrderUseCase, Depends(get_create_order_usecase)],
) -> OrderSchema:
    """Оформить заказ из корзины. После оформления корзина очищается."""

    return await usecase.execute(user.id, payload)


@router.get("")
async def list_orders(
    user: CurrentUser,
    usecase: Annotated[ListOrdersUseCase, Depends(get_list_orders_usecase)],
    limit: Annotated[int, Query(ge=1, le=100)] = 50,
    offset: Annotated[int, Query(ge=0)] = 0,
) -> OrderListSchema:
    """Показать заказы покупателя."""

    return await usecase.execute(user.id, limit, offset)


@router.get("/{order_id}")
async def get_order(
    order_id: int,
    user: CurrentUser,
    usecase: Annotated[GetOrderUseCase, Depends(get_order_usecase)],
) -> OrderSchema:
    """Получить заказ покупателя."""

    return await usecase.execute(order_id, user.id)
