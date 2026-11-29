"""Сценарий изменения количества товара в корзине."""

from app.cart.exceptions import CartItemNotFoundError
from app.cart.models import Cart
from app.cart.repo import CartRepository
from app.cart.schemas import CartSchema
from app.cart.validators import validate_purchase
from app.catalog.models import PublicationStatus


class SetCartItemQuantityUseCase:
    """Задать новое количество товара, который уже лежит в корзине."""

    def __init__(self, cart: CartRepository) -> None:
        """Подключить корзину."""

        self.cart = cart

    async def execute(self, user_id: int, product_id: int, quantity: int) -> CartSchema:
        """Изменить количество товара в корзине."""

        await self.cart.lock_cart(user_id)
        item = await self.cart.get_item(user_id, product_id)
        if item is None or item.product.status != PublicationStatus.PUBLISHED:
            raise CartItemNotFoundError(product_id)

        validate_purchase(item.product, quantity)

        item.quantity = quantity
        await self.cart.save_item(item)

        items = await self.cart.list_items(user_id)

        return CartSchema.model_validate(Cart(items))
