"""Входные и выходные схемы заказов покупателя."""

from datetime import datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field

from app.orders.models import DeliveryMethod, Order, OrderStatus, PaymentStatus


class OrderCreateIn(BaseModel):
    """Данные покупателя для оформления заказа. Состав берётся из корзины."""

    model_config = ConfigDict(str_strip_whitespace=True)

    customer_name: str = Field(..., min_length=2, max_length=150, description="Имя покупателя")
    customer_phone: str = Field(..., min_length=5, max_length=32, description="Телефон")
    customer_email: EmailStr | None = Field(None, description="Email для связи")
    delivery_method: DeliveryMethod = Field(..., description="Способ получения")
    payment_method: Literal["card", "invoice"] | None = None
    delivery_address: str | None = Field(None, max_length=500, description="Адрес доставки")
    comment: str | None = Field(None, max_length=1000, description="Комментарий к заказу")


class OrderItemOut(BaseModel):
    """Позиция заказа."""

    product_id: int | None = Field(None, description="ID товара. Пусто, если товар удалён")
    product_name: str = Field(..., description="Название на момент заказа")
    product_sku: str | None = Field(None, description="Артикул на момент заказа")
    image_url: str | None = Field(None, description="Главное фото товара, если он ещё в каталоге")
    price: Decimal = Field(..., description="Цена на момент заказа")
    quantity: int = Field(..., description="Количество")
    subtotal: Decimal = Field(..., description="Стоимость позиции")


class OrderOut(BaseModel):
    """Заказ: состав, сумма, контакты и статусы."""

    id: int = Field(..., description="Номер заказа")
    status: OrderStatus = Field(..., description="Статус заказа")
    tracking_number: str | None = None
    payment_status: PaymentStatus = Field(..., description="Статус оплаты")
    customer_name: str = Field(..., description="Имя покупателя")
    customer_phone: str = Field(..., description="Телефон")
    customer_email: str | None = Field(None, description="Email")
    delivery_method: DeliveryMethod = Field(..., description="Способ получения")
    delivery_address: str | None = Field(None, description="Адрес доставки")
    comment: str | None = Field(None, description="Комментарий")
    items: list[OrderItemOut] = Field(..., description="Состав заказа")
    total: Decimal = Field(..., description="Итоговая стоимость")
    created_at: datetime = Field(..., description="Когда оформлен")

    @classmethod
    def from_order(cls, order: Order) -> "OrderOut":
        """Собрать заказ для покупателя."""

        return cls.model_validate(order, from_attributes=True)


class OrderListOut(BaseModel):
    """Страница заказов покупателя."""

    orders: list[OrderOut]
    total: int = Field(..., description="Сколько всего заказов")

    @classmethod
    def from_orders(cls, orders: list[Order], total: int) -> "OrderListOut":
        """Собрать страницу заказов покупателя."""

        return cls(orders=[OrderOut.from_order(order) for order in orders], total=total)
