"""Отправка сообщений в Telegram."""

from app.support.keyboards import reply_button
from requests import RequestException
from telebot import TeleBot
from telebot.apihelper import ApiException
from telebot.types import InlineKeyboardMarkup


class TelegramDelivery:
    """Доставка заявок и ответов в Telegram."""

    def __init__(self, bot: TeleBot, owner_chat_id: int) -> None:
        """Привязать отправку к боту и чату владельца."""

        self.bot = bot
        self.owner_chat_id = owner_chat_id

    def send_request(self, request_id: str, text: str) -> bool:
        """Отправить владельцу заявку с кнопкой ответа."""

        return self.send_message(self.owner_chat_id, text, reply_button(request_id))

    def send_message(
        self, chat_id: int, text: str, reply_markup: InlineKeyboardMarkup | None = None
    ) -> bool:
        """Сообщить, принял ли Telegram сообщение."""

        try:
            self.bot.send_message(chat_id, text, reply_markup=reply_markup)
        except (RequestException, ApiException):
            return False
        return True
