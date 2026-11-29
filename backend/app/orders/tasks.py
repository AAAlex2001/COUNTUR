"""Фоновая задача почтового обработчика: одно письмо о заказе за вызов."""

from app.contacts.repo import ContactsSettingsRepository
from app.core.config import get_settings
from app.core.database import SessionLocal
from app.core.mail import EmailClient
from app.orders.mail_queue_repo import OrderMailQueue
from app.orders.usecases.send_order_mail import SendOrderMailUseCase


async def send_next_order_mail() -> bool:
    """Обработать одно письмо по заказу."""

    settings = get_settings()

    async with SessionLocal() as db:
        usecase = SendOrderMailUseCase(
            queue=OrderMailQueue(db),
            contacts=ContactsSettingsRepository(db),
            settings=settings,
            mail=EmailClient(settings),
        )
        return await usecase.execute()
