"""Обработчики команд, сообщений и кнопок Telegram."""

from collections.abc import Callable

from app.support.keyboards import REPLY_PREFIX
from app.support.messages import DialogNotice
from app.support.reply_dialog import ReplyDialog
from app.support.request_dialog import RequestDialog
from telebot import TeleBot
from telebot.types import CallbackQuery, Message


def is_reply_button(call: CallbackQuery) -> bool:
    """Распознать кнопку ответа."""

    return bool(call.data and call.data.startswith(REPLY_PREFIX))


class SupportHandlers:
    """Команды и сообщения поддержки."""

    def __init__(
        self,
        bot: TeleBot,
        owner_chat_id: int,
        requests: RequestDialog,
        replies: ReplyDialog,
    ) -> None:
        """Подключить диалоги поддержки."""

        self.bot = bot
        self.owner_chat_id = owner_chat_id
        self.requests = requests
        self.replies = replies
        self.pending_event: tuple[int, int | str] | None = None
        self.pending_notice: DialogNotice | None = None

    def register(self) -> None:
        """Подключить команды Telegram."""

        self.bot.register_message_handler(
            self.start, commands=["start"], chat_types=["private"]
        )
        self.bot.register_message_handler(
            self.cancel, commands=["cancel"], chat_types=["private"]
        )
        self.bot.register_message_handler(
            self.receive_text, content_types=["text"], chat_types=["private"]
        )
        self.bot.register_callback_query_handler(
            self.select_reply, func=is_reply_button
        )

    def start(self, message: Message) -> None:
        """Начать обращение."""

        chat_id = message.chat.id
        if chat_id == self.owner_chat_id:
            self.replies.selected_request_id = None
        self.send_notice(
            chat_id, message.message_id, lambda: self.requests.start(chat_id)
        )

    def cancel(self, message: Message) -> None:
        """Отменить текущий диалог."""

        chat_id = message.chat.id
        self.send_notice(
            chat_id, message.message_id, lambda: self.cancel_dialog(chat_id)
        )

    def cancel_dialog(self, chat_id: int) -> DialogNotice:
        """Завершить ответ владельца или сбросить форму."""

        if chat_id == self.owner_chat_id and self.replies.selected_request_id is not None:
            self.replies.selected_request_id = None
            return DialogNotice("Ответ отменён.")
        return self.requests.start(chat_id)

    def select_reply(self, call: CallbackQuery) -> None:
        """Выбрать заявку для ответа."""

        pressed_by_owner = (
            call.message is not None
            and call.from_user.id == self.owner_chat_id
            and call.message.chat.id == self.owner_chat_id
        )
        if not pressed_by_owner:
            self.replies.acknowledge(call.id, "Эта кнопка доступна только владельцу.")
            return

        self.send_notice(self.owner_chat_id, call.id, lambda: self.replies.select(call))

    def receive_text(self, message: Message) -> None:
        """Принять сообщение в диалоге."""

        self.send_notice(
            message.chat.id, message.message_id, lambda: self.accept_text(message)
        )

    def accept_text(self, message: Message) -> DialogNotice | None:
        """Передать текст ответу владельца или заявке покупателя."""

        text = message.text.strip()
        owner_is_replying = (
            message.chat.id == self.owner_chat_id
            and message.from_user.id == self.owner_chat_id
            and self.replies.selected_request_id is not None
        )
        if owner_is_replying:
            return self.replies.answer(self.replies.selected_request_id, text)

        return self.requests.receive(message.chat.id, text)

    def send_notice(
        self,
        chat_id: int,
        event_id: int | str,
        prepare: Callable[[], DialogNotice | None],
    ) -> None:
        """Отправить подсказку; при повторе события дослать прежнюю, не повторяя шаг."""

        event = (chat_id, event_id)
        if event != self.pending_event:
            self.pending_notice = prepare()
            self.pending_event = event

        if self.pending_notice is None:
            self.pending_event = None
            return

        notice = self.pending_notice
        if notice.intro:
            self.bot.send_message(chat_id, notice.intro)
        self.bot.send_message(chat_id, notice.text, reply_markup=notice.keyboard)

        self.pending_event = None
        self.pending_notice = None
