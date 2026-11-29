"""Изменение статусов заказа в админке."""

from app.catalog.products_repo import ProductRepository
from app.orders.admin_repo import AdminOrderRepository
from app.orders.admin_schemas import AdminOrderOut, AdminOrderStatusUpdateIn
from app.orders.exceptions import OrderNotFoundError
from app.orders.mail_queue_repo import OrderMailQueue
from app.orders.models import DeliveryMethod, Order, OrderMailKind, OrderStatus
from app.orders.stock import restore_stock
from app.orders.validators import validate_status_change


class UpdateOrderStatusUseCase:
    """Изменить статус заказа, статус оплаты и трек-номер."""

    def __init__(
        self, orders: AdminOrderRepository, products: ProductRepository, mail: OrderMailQueue
    ) -> None:
        """Подключить заказы, остатки и очередь писем."""

        self.orders = orders
        self.products = products
        self.mail = mail

    async def execute(self, order_id: int, payload: AdminOrderStatusUpdateIn) -> AdminOrderOut:
        """Обновить статусы заказа. Первая отмена возвращает товары на склад."""

        order = await self.orders.lock_by_id(order_id)

        if order is None:
            raise OrderNotFoundError(order_id)

        validate_status_change(order.status, payload.status)

        if payload.status == OrderStatus.CANCELED and order.status != OrderStatus.CANCELED:
            await self.restore_order_stock(order)

        if payload.status is not None:
            order.status = payload.status
        if payload.payment_status is not None:
            order.payment_status = payload.payment_status
        if payload.tracking_number is not None:
            order.tracking_number = payload.tracking_number

        await self.queue_shipment_notice(order)
        order = await self.orders.save(order)

        return AdminOrderOut.from_order(order)

    async def restore_order_stock(self, order: Order) -> None:
        """Вернуть на склад остатки товаров отменённого заказа."""

        product_ids = [item.product_id for item in order.items if item.product_id is not None]
        products = await self.products.lock_for_stock(product_ids)

        for item in order.items:
            if item.product_id in products:
                restore_stock(products[item.product_id], item.quantity)

    async def queue_shipment_notice(self, order: Order) -> None:
        """Поставить в очередь письмо с трек-номером, если заказ отправлен."""

        if not order.buyer.notify_orders or order.delivery_method == DeliveryMethod.PICKUP:
            return

        if order.status == OrderStatus.SHIPPED and order.tracking_number:
            await self.mail.enqueue(
                order, kind=OrderMailKind.SHIPMENT, reference=order.tracking_number
            )
