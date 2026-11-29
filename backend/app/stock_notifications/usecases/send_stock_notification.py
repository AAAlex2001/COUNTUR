"""Сценарий отправки одного письма о поступлении."""

import logging
from datetime import UTC, datetime, timedelta

from app.core.exceptions import MailDeliveryError, MailNotConfiguredError
from app.core.mail import EmailClient
from app.stock_notifications.letters import stock_notification
from app.stock_notifications.repo import StockSubscriptionRepository

logger = logging.getLogger(__name__)

RETRY_DELAY = timedelta(minutes=5)


class SendStockNotificationUseCase:
    """Отправить письмо о поступлении товара."""

    def __init__(
        self, subscriptions: StockSubscriptionRepository, mail: EmailClient, site_url: str
    ) -> None:
        """Запомнить подписки, почту и адрес магазина."""

        self.subscriptions = subscriptions
        self.mail = mail
        self.site_url = site_url

    async def execute(self) -> bool:
        """Отправить письмо по ближайшей подписке из очереди; False, если очередь пуста."""

        subscription = await self.subscriptions.lock_next_ready()
        if subscription is None:
            return False

        email = await self.subscriptions.get_recipient_email(subscription.user_id)
        product = await self.subscriptions.get_product(subscription.product_id)
        letter = stock_notification(product.name, product.slug, self.site_url)

        try:
            await self.mail.send(email, letter)
        except (MailDeliveryError, MailNotConfiguredError):
            logger.warning("Отложено письмо о поступлении товара %s", product.id)
            await self.subscriptions.postpone(subscription, datetime.now(UTC) + RETRY_DELAY)
            return True

        await self.subscriptions.delete(subscription)
        return True
