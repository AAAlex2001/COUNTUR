from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field

from app.orders.models import DeliveryMethod, OrderStatus, PaymentStatus


class OrderItemSchema(BaseModel):
    """Позиция заказа."""

    model_config = ConfigDict(from_attributes=True)

    product_id: int | None = Field(None, description="ID товара. Пусто, если товар удалён")
    product_name: str = Field(..., description="Название на момент заказа")
    product_sku: str | None = Field(None, description="Артикул на момент заказа")
    image_url: str | None = Field(None, description="Главное фото товара, если он ещё в каталоге")
    price: Decimal = Field(..., description="Цена на момент заказа")
    quantity: int = Field(..., description="Количество")
    subtotal: Decimal = Field(..., description="Стоимость позиции")


class OrderSchema(BaseModel):
    """Заказ: состав, сумма, контакты и статусы."""

    model_config = ConfigDict(from_attributes=True)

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
    items: list[OrderItemSchema] = Field(..., description="Состав заказа")
    total: Decimal = Field(..., description="Итоговая стоимость")
    created_at: datetime = Field(..., description="Когда оформлен")


class OrderListSchema(BaseModel):
    """Страница заказов покупателя."""

    orders: list[OrderSchema]
    total: int = Field(..., description="Сколько всего заказов")
