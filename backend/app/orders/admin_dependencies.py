"""Сборка сценариев заказов в админке."""

from typing import Annotated

from fastapi import Depends

from app.catalog.products_repo import ProductRepository
from app.core.config import Settings, get_settings
from app.core.database import DatabaseSession
from app.orders.admin_repo import AdminOrderRepository
from app.orders.mail_queue_repo import OrderMailQueue
from app.orders.usecases.admin.get_admin_order import GetAdminOrderUseCase
from app.orders.usecases.admin.list_admin_orders import ListAdminOrdersUseCase
from app.orders.usecases.admin.update_order_status import UpdateOrderStatusUseCase


def get_list_orders_usecase(
    db: DatabaseSession,
    settings: Annotated[Settings, Depends(get_settings)],
) -> ListAdminOrdersUseCase:
    """Собрать сценарий списка заказов магазина."""

    return ListAdminOrdersUseCase(
        orders=AdminOrderRepository(db),
        settings=settings,
    )


def get_order_usecase(db: DatabaseSession) -> GetAdminOrderUseCase:
    """Собрать сценарий просмотра заказа в админке."""

    return GetAdminOrderUseCase(orders=AdminOrderRepository(db))


def get_update_order_status_usecase(db: DatabaseSession) -> UpdateOrderStatusUseCase:
    """Собрать сценарий изменения статусов заказа."""

    return UpdateOrderStatusUseCase(
        orders=AdminOrderRepository(db),
        products=ProductRepository(db),
        mail=OrderMailQueue(db),
    )
