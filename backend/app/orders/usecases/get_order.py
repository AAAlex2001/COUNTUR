from app.orders.exceptions import OrderNotFoundError
from app.orders.order_details import OrderSchema
from app.orders.orders_repo import OrderRepository


class GetOrderUseCase:
    """Получить заказ покупателя."""

    def __init__(self, orders: OrderRepository) -> None:
        """Подключить заказы."""

        self.orders = orders

    async def execute(self, order_id: int, user_id: int) -> OrderSchema:
        """Получить заказ покупателя."""

        order = await self.orders.get_for_user(order_id, user_id)
        if order is None:
            raise OrderNotFoundError(order_id)

        return OrderSchema.model_validate(order)
