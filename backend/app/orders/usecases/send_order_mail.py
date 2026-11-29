"""Отправка очередного письма о заказе из очереди."""

import logging
from datetime import UTC, datetime, timedelta

from app.contacts.repo import ContactsSettingsRepository
from app.core.config import Settings
from app.core.exceptions import MailDeliveryError, MailNotConfiguredError
from app.core.mail import EmailClient
from app.core.mail_content import MailContent
from app.orders.letters import order_confirmation, shipment_notice
from app.orders.mail_queue_repo import OrderMailQueue
from app.orders.models import Order, OrderMail, OrderMailKind, OrderStatus

logger = logging.getLogger(__name__)

RETRY_DELAY = timedelta(minutes=5)


def should_send(order: Order, job: OrderMail) -> bool:
    """Проверить, что письмо ещё нужно: покупатель подписан, заказ не отменён, трек тот же."""

    if not order.buyer.notify_orders or order.status == OrderStatus.CANCELED:
        return False

    if job.kind == OrderMailKind.CONFIRMATION:
        return True

    return (
        order.status in (OrderStatus.SHIPPED, OrderStatus.COMPLETED)
        and order.tracking_number == job.reference
    )


class SendOrderMailUseCase:
    """Отправка письма о заказе."""

    def __init__(
        self,
        queue: OrderMailQueue,
        contacts: ContactsSettingsRepository,
        settings: Settings,
        mail: EmailClient,
    ) -> None:
        """Подключить очередь и почту."""

        self.queue = queue
        self.contacts = contacts
        self.settings = settings
        self.mail = mail

    async def execute(self) -> bool:
        """Отправить следующее письмо из очереди; False, если очередь пуста."""

        job = await self.queue.lock_next_pending()
        if job is None:
            return False

        order = await self.queue.get_order(job.order_id)
        if not should_send(order, job):
            await self.queue.discard(job)
            return True

        letter = await self.prepare_letter(order, job)
        recipient = order.customer_email or order.buyer.email

        try:
            await self.mail.send(recipient, letter)
        except (MailDeliveryError, MailNotConfiguredError):
            logger.warning("Отложена отправка письма %s по заказу %s", job.kind, job.order_id)
            await self.queue.postpone(job, datetime.now(UTC) + RETRY_DELAY)
            return True

        await self.queue.mark_sent(job)
        return True

    async def prepare_letter(self, order: Order, job: OrderMail) -> MailContent:
        """Подготовить письмо покупателю."""

        if job.kind == OrderMailKind.CONFIRMATION:
            contacts = await self.contacts.get()
            return order_confirmation(order, contacts.phone, self.settings)

        return shipment_notice(order, job.reference, self.settings)
