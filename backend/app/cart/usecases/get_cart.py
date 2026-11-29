"""Сценарий просмотра корзины."""

from app.cart.repo import CartRepository
from app.cart.schemas import CartOut


class GetCartUseCase:
    """Показать корзину."""

    def __init__(self, cart: CartRepository) -> None:
        """Подключить корзину."""

        self.cart = cart

    async def execute(self, user_id: int) -> CartOut:
        """Показать корзину."""

        items = await self.cart.list_items(user_id)

        return CartOut.from_items(items)
