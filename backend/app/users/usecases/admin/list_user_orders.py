"""Сценарий заказов покупателя в админке."""

from app.orders.admin_repo import AdminOrderRepository, OrderFilter
from app.orders.admin_schemas import AdminOrderListOut
from app.users.admin_repo import AdminUserRepository
from app.users.exceptions import UserNotFoundError


class ListUserOrdersUseCase:
    """Показать заказы покупателя."""

    def __init__(self, orders: AdminOrderRepository, users: AdminUserRepository) -> None:
        """Подключить заказы и покупателей."""

        self.orders = orders
        self.users = users

    async def execute(self, user_id: int, limit: int, offset: int) -> AdminOrderListOut:
        """Показать страницу заказов покупателя."""

        user = await self.users.get_by_id(user_id)
        if user is None:
            raise UserNotFoundError(user_id)

        filters = OrderFilter(user_id=user.id)
        orders = await self.orders.list_orders(filters, limit, offset)
        total = await self.orders.count_orders(filters)

        return AdminOrderListOut.from_orders(orders, total)
