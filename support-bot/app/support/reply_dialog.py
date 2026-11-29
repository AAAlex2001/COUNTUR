"""Диалог владельца: выбор заявки и ответ покупателю."""

from app.support.keyboards import REPLY_PREFIX
from app.support.messages import DialogNotice
from app.support.repo import ReplyRepository
from app.support.usecases.reply_to_request import ReplyResult, ReplyToRequestUseCase
from telebot import TeleBot
from telebot.apihelper import ApiTelegramException
from telebot.types import CallbackQuery

REPLY_MESSAGES = {
    ReplyResult.SENT: "Ответ по заявке #{request_id} отправлен пользователю.",
    ReplyResult.CLOSED: "Заявка не найдена или на неё уже ответили.",
    ReplyResult.INVALID: "Введите непустой ответ, который поместится в одно сообщение.",
    ReplyResult.FAILED: "Не удалось отправить ответ пользователю. Повторите отправку.",
    ReplyResult.DELIVERED_BUT_OPEN: "Ответ отправлен, но закрыть заявку #{request_id} не удалось.",
}


def is_expired_callback(error: ApiTelegramException) -> bool:
    """Распознать отказ Telegram подтвердить устаревшее нажатие кнопки."""

    if error.error_code != 400:
        return False

    description = error.description.lower()
    return "query is too old" in description or "query id is invalid" in description


class ReplyDialog:
    """Ответы владельца магазина."""

    def __init__(
        self,
        bot: TeleBot,
        replies: ReplyRepository,
        send_reply: ReplyToRequestUseCase,
    ) -> None:
        """Подключить ответы поддержки."""

        self.bot = bot
        self.replies = replies
        self.send_reply = send_reply
        self.selected_request_id: str | None = None

    def acknowledge(self, callback_id: str, text: str | None = None) -> None:
        """Подтвердить нажатие кнопки; устаревшее нажатие пропустить."""

        try:
            self.bot.answer_callback_query(callback_id, text)
        except ApiTelegramException as error:
            if not is_expired_callback(error):
                raise

    def select(self, call: CallbackQuery) -> DialogNotice | None:
        """Выбрать открытое обращение."""

        request_id = call.data.removeprefix(REPLY_PREFIX)
        if self.replies.get_recipient(request_id) is None:
            self.acknowledge(call.id, REPLY_MESSAGES[ReplyResult.CLOSED])
            self.selected_request_id = None
            return None

        self.acknowledge(call.id)
        self.selected_request_id = request_id
        return DialogNotice(
            f"Напишите ответ для заявки #{request_id}. Для отмены отправьте /cancel."
        )

    def answer(self, request_id: str, text: str) -> DialogNotice:
        """Ответить по выбранной заявке."""

        result = self.send_reply.execute(request_id, text)
        if result in (
            ReplyResult.SENT,
            ReplyResult.CLOSED,
            ReplyResult.DELIVERED_BUT_OPEN,
        ):
            self.selected_request_id = None

        return DialogNotice(REPLY_MESSAGES[result].format(request_id=request_id))
