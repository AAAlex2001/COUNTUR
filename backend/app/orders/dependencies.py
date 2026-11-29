"""Сборка сценариев заказов покупателя."""

from app.cart.repo import CartRepository
from app.catalog.products_repo import ProductRepository
from app.core.database import DatabaseSession
from app.orders.mail_queue_repo import OrderMailQueue
from app.orders.orders_repo import OrderRepository
from app.orders.usecases.create_order import CreateOrderUseCase
from app.orders.usecases.get_order import GetOrderUseCase
from app.orders.usecases.list_orders import ListOrdersUseCase


def get_create_order_usecase(db: DatabaseSession) -> CreateOrderUseCase:
    """Собрать сценарий оформления заказа."""

    return CreateOrderUseCase(
        orders=OrderRepository(db),
        cart=CartRepository(db),
        products=ProductRepository(db),
        mail=OrderMailQueue(db),
    )


def get_list_orders_usecase(db: DatabaseSession) -> ListOrdersUseCase:
    """Собрать сценарий списка заказов покупателя."""

    return ListOrdersUseCase(orders=OrderRepository(db))


def get_order_usecase(db: DatabaseSession) -> GetOrderUseCase:
    """Собрать сценарий просмотра заказа покупателем."""

    return GetOrderUseCase(orders=OrderRepository(db))
