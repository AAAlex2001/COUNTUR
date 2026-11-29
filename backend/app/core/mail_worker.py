"""Фоновый почтовый обработчик: очереди писем о заказах и о поступлении товара."""

import asyncio
import logging
from collections.abc import Awaitable, Callable
from contextlib import suppress

from app.orders.tasks import send_next_order_mail
from app.stock_notifications.tasks import send_next_stock_notification

logger = logging.getLogger(__name__)
POLL_INTERVAL_SECONDS = 30


async def wait_for_new_mail(stop: asyncio.Event) -> None:
    """Подождать POLL_INTERVAL_SECONDS или до сигнала остановки — что наступит раньше."""

    with suppress(TimeoutError):
        await asyncio.wait_for(stop.wait(), timeout=POLL_INTERVAL_SECONDS)


async def run_queue(send_next: Callable[[], Awaitable[bool]], stop: asyncio.Event) -> None:
    """Отправлять письма подряд, пока они есть; пустая очередь или ошибка — пауза до опроса."""

    while not stop.is_set():
        try:
            sent = await send_next()
        except Exception:
            logger.exception("Ошибка почтовой задачи %s", send_next.__name__)
            sent = False

        if not sent:
            await wait_for_new_mail(stop)


async def run_mail_queues(stop: asyncio.Event) -> None:
    """Обслуживать очереди заказов и поступлений параллельно."""

    await asyncio.gather(
        run_queue(send_next_order_mail, stop),
        run_queue(send_next_stock_notification, stop),
    )
