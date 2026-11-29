"""Маршруты заказов в админке."""

from datetime import date
from typing import Annotated

from fastapi import APIRouter, Depends, Query

from app.admin.dependencies import require_admin
from app.orders.admin_dependencies import (
    get_list_orders_usecase,
    get_order_usecase,
    get_update_order_status_usecase,
)
from app.orders.admin_schemas import AdminOrderListOut, AdminOrderOut, AdminOrderStatusUpdateIn
from app.orders.models import OrderStatus
from app.orders.usecases.admin.get_admin_order import GetAdminOrderUseCase
from app.orders.usecases.admin.list_admin_orders import ListAdminOrdersUseCase
from app.orders.usecases.admin.update_order_status import UpdateOrderStatusUseCase

router = APIRouter(
    prefix="/admin/orders",
    tags=["admin: orders"],
    dependencies=[Depends(require_admin)],
)


@router.get("")
async def list_orders(
    usecase: Annotated[ListAdminOrdersUseCase, Depends(get_list_orders_usecase)],
    number: Annotated[int | None, Query(ge=1, description="Номер заказа")] = None,
    created_on: Annotated[
        date | None, Query(description="Дата оформления, например 2026-10-02")
    ] = None,
    order_status: Annotated[
        OrderStatus | None, Query(alias="status", description="Статус заказа")
    ] = None,
    limit: Annotated[int, Query(ge=1, le=200)] = 50,
    offset: Annotated[int, Query(ge=0)] = 0,
) -> AdminOrderListOut:
    """Показать заказы магазина."""

    return await usecase.execute(number, created_on, order_status, limit, offset)


@router.get("/{order_id}")
async def get_order(
    order_id: int,
    usecase: Annotated[GetAdminOrderUseCase, Depends(get_order_usecase)],
) -> AdminOrderOut:
    """Показать заказ."""

    return await usecase.execute(order_id)


@router.patch("/{order_id}")
async def update_order_status(
    order_id: int,
    payload: AdminOrderStatusUpdateIn,
    usecase: Annotated[UpdateOrderStatusUseCase, Depends(get_update_order_status_usecase)],
) -> AdminOrderOut:
    """Изменить статус заказа и статус оплаты. Отмена возвращает товары на склад."""

    return await usecase.execute(order_id, payload)
