import logging
from collections.abc import Callable
from uuid import uuid4

from app.support.exceptions import ReplyStorageError
from app.support.repo import ReplyRepository

logger = logging.getLogger(__name__)


class ForwardRequestUseCase:
    """Передача обращения владельцу."""

    def __init__(
        self, send_request: Callable[[str, str], bool], replies: ReplyRepository
    ) -> None:
        """Подключить отправку обращений."""

        self.send_request = send_request
        self.replies = replies

    def execute(self, chat_id: int, text: str) -> bool:
        """Переслать обращение владельцу."""

        request_id = uuid4().hex
        try:
            self.replies.add(request_id, chat_id)
        except ReplyStorageError:
            logger.exception("Не удалось сохранить адресата заявки")
            return False

        if not self.send_request(request_id, text):
            logger.warning("Не удалось передать заявку %s владельцу", request_id)
            self.close_undelivered(request_id)
            return False

        return True

    def close_undelivered(self, request_id: str) -> None:
        """Закрыть недоставленное обращение."""

        try:
            self.replies.close(request_id)
        except ReplyStorageError:
            logger.exception("Не удалось закрыть недоставленную заявку %s", request_id)
