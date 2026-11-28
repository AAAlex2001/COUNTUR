from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field

from app.cart.validators import MAX_QUANTITY
from app.catalog.models import Availability
from app.catalog.product_details import BrandSchema


class CartItemAddSchema(BaseModel):
    """Добавление товара в корзину."""

    product_id: int = Field(..., description="ID товара")
    quantity: int = Field(1, ge=1, le=MAX_QUANTITY, description="Сколько штук добавить")


class CartItemUpdateSchema(BaseModel):
    """Новое количество товара в корзине."""

    quantity: int = Field(..., ge=1, le=MAX_QUANTITY, description="Сколько штук должно стать")


class CartProductSchema(BaseModel):
    """Товар в строке корзины."""

    model_config = ConfigDict(from_attributes=True)

    id: int = Field(..., description="ID товара")
    slug: str = Field(..., description="Адрес страницы товара")
    name: str = Field(..., description="Название")
    brand: BrandSchema | None = Field(None, description="Производитель")
    highlights: list[str] = Field(..., description="Ключевые характеристики")
    price: Decimal = Field(..., description="Текущая цена")
    old_price: Decimal | None = Field(None, description="Цена до скидки")
    availability: Availability = Field(..., description="Наличие")
    image_url: str | None = Field(None, description="Главное фото")


class CartItemSchema(BaseModel):
    """Строка корзины."""

    model_config = ConfigDict(from_attributes=True)

    product: CartProductSchema
    quantity: int = Field(..., description="Количество")
    subtotal: Decimal = Field(..., description="Стоимость строки")


class CartSchema(BaseModel):
    """Корзина целиком: состав и итоговая стоимость."""

    model_config = ConfigDict(from_attributes=True)

    items: list[CartItemSchema]
    total_quantity: int = Field(..., description="Сколько всего штук")
    total: Decimal = Field(..., description="Итоговая стоимость")


class CartPageSchema(BaseModel):
    """Страница корзины покупателя в админке."""

    items: list[CartItemSchema]
    total: int = Field(..., description="Сколько всего позиций в корзине")
