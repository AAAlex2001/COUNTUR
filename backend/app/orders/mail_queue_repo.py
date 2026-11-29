from sqlalchemy import func, or_, select
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import joinedload, selectinload

from app.orders.models import Order, OrderItem, OrderMail, OrderMailKind


class OrderMailQueue:
    """Очередь писем о заказах."""

    def __init__(self, db: AsyncSession) -> None:
        """Подключить очередь писем."""

        self.db = db

    async def enqueue(self, order: Order, kind: OrderMailKind, reference: str = "") -> None:
        """Поставить письмо в очередь."""

        await self.db.execute(
            insert(OrderMail)
            .values(order_id=order.id, kind=kind, reference=reference)
            .on_conflict_do_nothing()
        )

    async def next_pending(self) -> OrderMail | None:
        """Взять следующее письмо."""

        pending_confirmations = select(OrderMail.order_id).where(
            OrderMail.kind == OrderMailKind.CONFIRMATION,
            OrderMail.sent_at.is_(None),
        )

        ready = select(OrderMail).where(
            OrderMail.sent_at.is_(None),
            OrderMail.next_attempt_at <= func.now(),
            or_(
                OrderMail.kind != OrderMailKind.SHIPMENT,
                OrderMail.order_id.not_in(pending_confirmations),
            ),
        )
        query = (
            ready.order_by(OrderMail.next_attempt_at, OrderMail.order_id, OrderMail.kind)
            .limit(1)
            .with_for_update(skip_locked=True)
        )
        return await self.db.scalar(query)

    async def get_order(self, order_id: int) -> Order:
        """Получить покупателя и состав заказа для письма."""

        query = (
            select(Order)
            .where(Order.id == order_id)
            .options(
                joinedload(Order.buyer),
                selectinload(Order.items).raiseload(OrderItem.product),
            )
        )
        result = await self.db.execute(query)
        return result.scalar_one()

    async def discard(self, job: OrderMail) -> None:
        """Снять письмо с очереди."""

        await self.db.delete(job)
