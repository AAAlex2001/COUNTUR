from app.orders.order_details import OrderListSchema, OrderSchema
from app.orders.orders_repo import OrderRepository


class ListOrdersUseCase:
    """Показать заказы покупателя."""

    def __init__(self, orders: OrderRepository) -> None:
        """Подключить заказы."""

        self.orders = orders

    async def execute(self, user_id: int, limit: int, offset: int) -> OrderListSchema:
        """Показать заказы покупателя."""

        items = await self.orders.list_for_user(user_id, limit, offset)
        total = await self.orders.count_for_user(user_id)

        return OrderListSchema(
            orders=[OrderSchema.model_validate(item) for item in items], total=total
        )
