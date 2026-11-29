from pydantic import BaseModel, Field

from app.cart.schemas import CartItemSchema


class CartPageSchema(BaseModel):
    """Страница корзины покупателя в админке."""

    items: list[CartItemSchema]
    total: int = Field(..., description="Сколько всего позиций в корзине")
