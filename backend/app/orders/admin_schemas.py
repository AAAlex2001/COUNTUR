"""Входные и выходные схемы заказов в админке."""

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from app.orders.models import Order, OrderStatus, PaymentStatus
from app.orders.schemas import OrderOut


class AdminOrderOut(OrderOut):
    """Заказ для админки."""

    updated_at: datetime = Field(..., description="Когда изменён")

    @classmethod
    def from_order(cls, order: Order) -> "AdminOrderOut":
        """Собрать заказ для админки."""

        return cls.model_validate(order, from_attributes=True)


class AdminOrderListOut(BaseModel):
    """Страница списка заказов в админке."""

    orders: list[AdminOrderOut]
    total: int = Field(..., description="Сколько заказов подходит под фильтры")

    @classmethod
    def from_orders(cls, orders: list[Order], total: int) -> "AdminOrderListOut":
        """Собрать страницу заказов для админки."""

        return cls(orders=[AdminOrderOut.from_order(order) for order in orders], total=total)


class AdminOrderStatusUpdateIn(BaseModel):
    """Изменение статусов заказа. Передаются только поля, которые меняются."""

    model_config = ConfigDict(str_strip_whitespace=True)

    status: OrderStatus | None = Field(None, description="Новый статус заказа")
    payment_status: PaymentStatus | None = Field(None, description="Новый статус оплаты")
    tracking_number: str | None = Field(None, min_length=1, max_length=100)
