"""Список заказов покупателя."""

from app.orders.orders_repo import OrderRepository
from app.orders.schemas import OrderListOut


class ListOrdersUseCase:
    """Показать заказы покупателя."""

    def __init__(self, orders: OrderRepository) -> None:
        """Подключить заказы."""

        self.orders = orders

    async def execute(self, user_id: int, limit: int, offset: int) -> OrderListOut:
        """Показать заказы покупателя."""

        orders = await self.orders.list_for_user(user_id, limit, offset)
        total = await self.orders.count_for_user(user_id)

        return OrderListOut.from_orders(orders, total)
