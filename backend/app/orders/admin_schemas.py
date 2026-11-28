from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field

from app.orders.models import OrderStatus, PaymentStatus
from app.orders.order_details import OrderSchema


class OrderAdminSchema(OrderSchema):
    """Заказ для админки."""

    updated_at: datetime = Field(..., description="Когда изменён")


class OrderAdminListSchema(BaseModel):
    """Страница списка заказов в админке."""

    orders: list[OrderAdminSchema]
    total: int = Field(..., description="Сколько заказов подходит под фильтры")


class OrderStatusUpdateSchema(BaseModel):
    """Изменение статусов заказа. Передаются только поля, которые меняются."""

    model_config = ConfigDict(str_strip_whitespace=True)

    status: OrderStatus | None = Field(None, description="Новый статус заказа")
    payment_status: PaymentStatus | None = Field(None, description="Новый статус оплаты")
    tracking_number: str | None = Field(None, min_length=1, max_length=100)
