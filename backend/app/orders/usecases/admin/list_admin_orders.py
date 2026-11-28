from datetime import date

from app.core.config import Settings
from app.orders.admin_repo import AdminOrderRepository, OrderFilter
from app.orders.admin_schemas import OrderAdminListSchema, OrderAdminSchema
from app.orders.models import OrderStatus
from app.orders.validators import day_bounds


class ListAdminOrdersUseCase:
    """Показать заказы магазина."""

    def __init__(self, orders: AdminOrderRepository, settings: Settings) -> None:
        """Подключить заказы и настройки магазина."""

        self.orders = orders
        self.settings = settings

    async def execute(
        self,
        number: int | None,
        created_on: date | None,
        order_status: OrderStatus | None,
        limit: int,
        offset: int,
    ) -> OrderAdminListSchema:
        """Показать заказы магазина."""

        period = day_bounds(created_on, self.settings.shop_timezone) if created_on else None
        filters = OrderFilter(number=number, status=order_status, period=period)
        items = await self.orders.list_orders(filters, limit, offset)
        total = await self.orders.count_orders(filters)

        return OrderAdminListSchema(
            orders=[OrderAdminSchema.model_validate(item) for item in items],
            total=total,
        )
