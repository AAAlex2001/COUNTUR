"""Клавиатуры Telegram."""

from telebot.types import (
    InlineKeyboardButton,
    InlineKeyboardMarkup,
    ReplyKeyboardMarkup,
)

REPLY_PREFIX = "reply:"
TOPICS = ["Совместимость комплектующих", "Гарантия", "Обслуживание"]
BACK = "Назад"
NEW_REQUEST = "Новое обращение"


def reply_keyboard(labels: list[str]) -> ReplyKeyboardMarkup:
    """Показать варианты ответа. Кнопки не прячутся, пока бот не пришлёт другие."""

    keyboard = ReplyKeyboardMarkup(resize_keyboard=True, is_persistent=True)
    for label in labels:
        keyboard.row(label)
    return keyboard


def form_keyboard(answers: list[str]) -> ReplyKeyboardMarkup:
    """Кнопки при заполнении заявки: ответы шага, шаг назад и новое обращение."""

    keyboard = reply_keyboard(answers)
    keyboard.row(BACK, NEW_REQUEST)
    return keyboard


def reply_button(request_id: str) -> InlineKeyboardMarkup:
    """Добавить кнопку ответа."""

    keyboard = InlineKeyboardMarkup()
    keyboard.add(
        InlineKeyboardButton("Ответить", callback_data=f"{REPLY_PREFIX}{request_id}")
    )
    return keyboard
