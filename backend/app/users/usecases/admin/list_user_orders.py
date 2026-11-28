from app.orders.admin_repo import AdminOrderRepository, OrderFilter
from app.orders.admin_schemas import OrderAdminListSchema, OrderAdminSchema
from app.users.admin_repo import AdminUserRepository
from app.users.exceptions import UserNotFoundError


class ListUserOrdersUseCase:
    """Показать заказы покупателя."""

    def __init__(self, orders: AdminOrderRepository, users: AdminUserRepository) -> None:
        """Подключить заказы и покупателей."""

        self.orders = orders
        self.users = users

    async def execute(self, user_id: int, limit: int, offset: int) -> OrderAdminListSchema:
        """Показать заказы покупателя."""

        user = await self.users.get_by_id(user_id)
        if user is None:
            raise UserNotFoundError(user_id)

        filters = OrderFilter(user_id=user.id)
        items = await self.orders.list_orders(filters, limit, offset)
        total = await self.orders.count_orders(filters)

        return OrderAdminListSchema(
            orders=[OrderAdminSchema.model_validate(item) for item in items],
            total=total,
        )
