"""Очередь писем о заказах в базе."""

from datetime import UTC, datetime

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
        """Поставить письмо в очередь. Повтор того же письма игнорирует первичный ключ."""

        query = (
            insert(OrderMail)
            .values(order_id=order.id, kind=kind, reference=reference)
            .on_conflict_do_nothing()
        )
        await self.db.execute(query)

    async def lock_next_pending(self) -> OrderMail | None:
        """Заблокировать следующее письмо, срок которого наступил, или None.

        Письмо с трек-номером ждёт, пока не уйдёт подтверждение того же заказа.
        Строка блокируется, другой обработчик её пропустит.
        """

        pending_confirmations = select(OrderMail.order_id).where(
            OrderMail.kind == OrderMailKind.CONFIRMATION,
            OrderMail.sent_at.is_(None),
        )
        query = (
            select(OrderMail)
            .where(
                OrderMail.sent_at.is_(None),
                OrderMail.next_attempt_at <= func.now(),
                or_(
                    OrderMail.kind != OrderMailKind.SHIPMENT,
                    OrderMail.order_id.not_in(pending_confirmations),
                ),
            )
            .order_by(OrderMail.next_attempt_at, OrderMail.order_id, OrderMail.kind)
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
        """Снять ненужное письмо с очереди и сохранить."""

        await self.db.delete(job)
        await self.db.commit()

    async def postpone(self, job: OrderMail, next_attempt_at: datetime) -> None:
        """Отложить письмо до следующей попытки и сохранить."""

        job.next_attempt_at = next_attempt_at
        await self.db.commit()

    async def mark_sent(self, job: OrderMail) -> None:
        """Отметить письмо отправленным сейчас и сохранить."""

        job.sent_at = datetime.now(UTC)
        await self.db.commit()
