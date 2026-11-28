from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field

from app.orders.models import DeliveryMethod


class OrderCreateSchema(BaseModel):
    """Данные покупателя для оформления заказа. Состав берётся из корзины."""

    model_config = ConfigDict(str_strip_whitespace=True)

    customer_name: str = Field(..., min_length=2, max_length=150, description="Имя покупателя")
    customer_phone: str = Field(..., min_length=5, max_length=32, description="Телефон")
    customer_email: EmailStr | None = Field(None, description="Email для связи")
    delivery_method: DeliveryMethod = Field(..., description="Способ получения")
    payment_method: Literal["card", "invoice"] | None = None
    delivery_address: str | None = Field(None, max_length=500, description="Адрес доставки")
    comment: str | None = Field(None, max_length=1000, description="Комментарий к заказу")
