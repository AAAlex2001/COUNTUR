"""Просмотр заказа в админке."""

from app.orders.admin_repo import AdminOrderRepository
from app.orders.admin_schemas import AdminOrderOut
from app.orders.exceptions import OrderNotFoundError


class GetAdminOrderUseCase:
    """Показать заказ."""

    def __init__(self, orders: AdminOrderRepository) -> None:
        """Подключить заказы."""

        self.orders = orders

    async def execute(self, order_id: int) -> AdminOrderOut:
        """Показать заказ."""

        order = await self.orders.get_by_id(order_id)

        if order is None:
            raise OrderNotFoundError(order_id)

        return AdminOrderOut.from_order(order)
