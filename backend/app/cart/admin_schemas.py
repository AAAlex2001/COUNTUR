"""Схемы ответов корзины для панели управления."""

from pydantic import BaseModel, Field

from app.cart.models import CartItem
from app.cart.schemas import CartItemOut


class AdminCartPageOut(BaseModel):
    """Страница корзины покупателя в админке."""

    items: list[CartItemOut]
    total: int = Field(..., description="Сколько всего позиций в корзине")

    @classmethod
    def from_items(cls, items: list[CartItem], total: int) -> "AdminCartPageOut":
        """Собрать страницу корзины."""

        return cls(items=[CartItemOut.from_item(item) for item in items], total=total)
