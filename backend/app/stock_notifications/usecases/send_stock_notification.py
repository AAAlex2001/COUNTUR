import logging
from datetime import UTC, datetime, timedelta

from app.core.mail import EmailClient, MailDeliveryError, MailNotConfiguredError
from app.stock_notifications.letters import stock_notification
from app.stock_notifications.repo import StockSubscriptionRepository

logger = logging.getLogger(__name__)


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
        """Обработать ближайшую подписку из очереди."""

        subscription = await self.subscriptions.next_subscription()
        if subscription is None:
            return False

        email = await self.subscriptions.recipient_email(subscription.user_id)
        name, slug = await self.subscriptions.product_details(subscription.product_id)
        letter = stock_notification(name, slug, self.site_url)

        try:
            await self.mail.send(email, letter)
        except (MailDeliveryError, MailNotConfiguredError):
            subscription.next_attempt_at = datetime.now(UTC) + timedelta(minutes=5)
            logger.warning(
                "Отложено письмо о поступлении товара %s", subscription.product_id
            )
        else:
            await self.subscriptions.mark_notified(subscription)

        return True
