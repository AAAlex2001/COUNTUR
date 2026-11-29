"""Фоновая отправка писем о поступлении."""

from app.core.config import get_settings
from app.core.database import SessionLocal
from app.core.mail import EmailClient
from app.stock_notifications.repo import StockSubscriptionRepository
from app.stock_notifications.usecases.send_stock_notification import SendStockNotificationUseCase


async def send_next_stock_notification() -> bool:
    """Обработать одно письмо о поступлении."""

    settings = get_settings()

    async with SessionLocal() as db:
        usecase = SendStockNotificationUseCase(
            subscriptions=StockSubscriptionRepository(db),
            mail=EmailClient(settings),
            site_url=settings.site_url,
        )
        return await usecase.execute()
