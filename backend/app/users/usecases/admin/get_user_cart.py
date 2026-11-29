from app.cart.admin_repo import AdminCartRepository
from app.cart.admin_schemas import CartPageSchema
from app.cart.schemas import CartItemSchema
from app.users.admin_repo import AdminUserRepository
from app.users.exceptions import UserNotFoundError


class GetUserCartUseCase:
    """Показать корзину покупателя."""

    def __init__(self, cart: AdminCartRepository, users: AdminUserRepository) -> None:
        """Подключить корзины и покупателей."""

        self.cart = cart
        self.users = users

    async def execute(self, user_id: int, limit: int, offset: int) -> CartPageSchema:
        """Показать корзину покупателя."""

        user = await self.users.get_by_id(user_id)
        if user is None:
            raise UserNotFoundError(user_id)

        items = await self.cart.page_items(user.id, limit, offset)
        total = await self.cart.count_items(user.id)

        rows = [CartItemSchema.model_validate(item) for item in items]

        return CartPageSchema(items=rows, total=total)
