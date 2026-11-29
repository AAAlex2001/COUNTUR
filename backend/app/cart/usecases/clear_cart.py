"""Сценарий очистки корзины."""

from app.cart.repo import CartRepository


class ClearCartUseCase:
    """Очистить корзину."""

    def __init__(self, cart: CartRepository) -> None:
        """Подключить корзину."""

        self.cart = cart

    async def execute(self, user_id: int) -> None:
        """Очистить корзину."""

        await self.cart.lock_cart(user_id)

        await self.cart.clear(user_id)
