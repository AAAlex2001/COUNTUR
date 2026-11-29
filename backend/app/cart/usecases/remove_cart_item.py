"""Сценарий удаления товара из корзины."""

from app.cart.exceptions import CartItemNotFoundError
from app.cart.repo import CartRepository
from app.cart.schemas import CartOut


class RemoveCartItemUseCase:
    """Убрать товар из корзины покупателя целиком, сколько бы штук ни лежало."""

    def __init__(self, cart: CartRepository) -> None:
        """Подключить корзину."""

        self.cart = cart

    async def execute(self, user_id: int, product_id: int) -> CartOut:
        """Вернуть корзину после удаления. Бросает CartItemNotFoundError."""

        await self.cart.lock_cart(user_id)

        item = await self.cart.get_item(user_id, product_id)
        if item is None:
            raise CartItemNotFoundError(product_id)

        await self.cart.remove(item)

        items = await self.cart.list_items(user_id)

        return CartOut.from_items(items)
