from app.cart.models import Cart
from app.cart.repo import CartRepository
from app.cart.schemas import CartSchema


class GetCartUseCase:
    """Показать корзину."""

    def __init__(self, cart: CartRepository) -> None:
        """Подключить корзину."""

        self.cart = cart

    async def execute(self, user_id: int) -> CartSchema:
        """Показать корзину."""

        items = await self.cart.list_items(user_id)

        return CartSchema.model_validate(Cart(items))
