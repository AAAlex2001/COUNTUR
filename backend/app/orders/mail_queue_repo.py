from sqlalchemy import and_, func, select
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy.orm import aliased, joinedload, selectinload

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

        confirmation = aliased(OrderMail)
        awaiting_confirmation = and_(
            OrderMail.kind == OrderMailKind.SHIPMENT,
            confirmation.order_id == OrderMail.order_id,
            confirmation.kind == OrderMailKind.CONFIRMATION,
            confirmation.sent_at.is_(None),
        )

        ready = select(OrderMail).outerjoin(confirmation, awaiting_confirmation).where(
            OrderMail.sent_at.is_(None),
            OrderMail.next_attempt_at <= func.now(),
            confirmation.order_id.is_(None),
        )
        oldest = ready.order_by(OrderMail.next_attempt_at, OrderMail.order_id, OrderMail.kind)
        return await self.db.scalar(oldest.limit(1).with_for_update(of=OrderMail, skip_locked=True))

    async def get_order(self, order_id: int) -> Order:
        """Получить покупателя и состав заказа для письма."""

        query = select(Order).where(Order.id == order_id).options(
            joinedload(Order.buyer),
            selectinload(Order.items).raiseload(OrderItem.product),
        )
        result = await self.db.execute(query)
        return result.scalar_one()

    async def discard(self, job: OrderMail) -> None:
        """Снять письмо с очереди."""

        await self.db.delete(job)
