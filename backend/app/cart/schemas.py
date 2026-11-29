"""Схемы запросов и ответов корзины."""

from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field

from app.cart.models import CartItem
from app.cart.validators import MAX_QUANTITY
from app.catalog.models import Availability
from app.catalog.schemas import BrandOut


class CartItemAddIn(BaseModel):
    """Добавление товара в корзину."""

    product_id: int = Field(..., description="ID товара")
    quantity: int = Field(1, ge=1, le=MAX_QUANTITY, description="Сколько штук добавить")


class CartItemQuantityIn(BaseModel):
    """Новое количество товара в корзине."""

    quantity: int = Field(..., ge=1, le=MAX_QUANTITY, description="Сколько штук должно стать")


class CartProductOut(BaseModel):
    """Товар в строке корзины."""

    model_config = ConfigDict(from_attributes=True)

    id: int = Field(..., description="ID товара")
    slug: str = Field(..., description="Адрес страницы товара")
    name: str = Field(..., description="Название")
    brand: BrandOut | None = Field(None, description="Производитель")
    highlights: list[str] = Field(..., description="Ключевые характеристики")
    price: Decimal = Field(..., description="Текущая цена")
    old_price: Decimal | None = Field(None, description="Цена до скидки")
    availability: Availability = Field(..., description="Наличие")
    image_url: str | None = Field(None, description="Главное фото")


class CartItemOut(BaseModel):
    """Строка корзины."""

    product: CartProductOut
    quantity: int = Field(..., description="Количество")
    subtotal: Decimal = Field(..., description="Стоимость строки")

    @classmethod
    def from_item(cls, item: CartItem) -> "CartItemOut":
        """Собрать строку корзины."""

        return cls.model_validate(item, from_attributes=True)


class CartOut(BaseModel):
    """Корзина целиком: состав и итоговая стоимость."""

    items: list[CartItemOut]
    total_quantity: int = Field(..., description="Сколько всего штук")
    total: Decimal = Field(..., description="Итоговая стоимость")

    @classmethod
    def from_items(cls, items: list[CartItem]) -> "CartOut":
        """Собрать корзину из её позиций."""

        return cls(
            items=[CartItemOut.from_item(item) for item in items],
            total_quantity=sum(item.quantity for item in items),
            total=sum((item.subtotal for item in items), Decimal(0)),
        )
