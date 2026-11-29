"""Сценарий ответа покупателю."""

import logging
from enum import Enum, auto

from app.support.exceptions import ReplyStorageError
from app.support.messages import message_fits
from app.support.repo import ReplyRepository
from app.support.telegram_delivery import TelegramDelivery

logger = logging.getLogger(__name__)


class ReplyResult(Enum):
    """Результат ответа покупателю."""

    SENT = auto()
    CLOSED = auto()
    INVALID = auto()
    FAILED = auto()
    DELIVERED_BUT_OPEN = auto()


class ReplyToRequestUseCase:
    """Ответ покупателю."""

    def __init__(self, delivery: TelegramDelivery, replies: ReplyRepository) -> None:
        """Подключить адресатов и отправку ответов."""

        self.delivery = delivery
        self.replies = replies

    def execute(self, request_id: str, text: str) -> ReplyResult:
        """Отправить ответ покупателю."""

        recipient = self.replies.get_recipient(request_id)
        if recipient is None:
            return ReplyResult.CLOSED

        message = f"Ответ поддержки по заявке #{request_id}:\n\n{text}"
        if not text or not message_fits(message):
            return ReplyResult.INVALID

        if not self.delivery.send_message(recipient, message):
            logger.warning("Не удалось отправить ответ по заявке %s", request_id)
            return ReplyResult.FAILED

        try:
            self.replies.close(request_id)
        except ReplyStorageError:
            logger.exception(
                "Ответ доставлен, но не удалось закрыть заявку %s", request_id
            )
            return ReplyResult.DELIVERED_BUT_OPEN

        return ReplyResult.SENT
