"""Тексты и сообщения диалога."""

from dataclasses import dataclass

from telebot.types import ReplyKeyboardMarkup


@dataclass(frozen=True)
class DialogNotice:
    """Сообщение участнику диалога. intro, если задан, уходит отдельным сообщением перед text."""

    text: str
    keyboard: ReplyKeyboardMarkup | None = None
    intro: str = ""


TELEGRAM_MESSAGE_LIMIT = 4096
ADDITION_PROMPT = "Что-то хотите дополнить? Напишите дополнение или нажмите «Нет»."


def request_instructions(topic: str) -> str:
    """Памятка заявки: тема и что покупателю нужно заполнить."""

    return (
        f"Заявка по теме «{topic}».\n\n"
        "Чтобы поддержка ответила вам, заполните 4 пункта. "
        "Бот спросит их по очереди, на каждый ответьте одним сообщением:\n"
        "1. Имя\n"
        "2. Username в Telegram\n"
        "3. Email\n"
        "4. Вопрос\n\n"
        "Ошиблись — нажмите «Назад». Начать заново — «Новое обращение»."
    )


def message_fits(text: str) -> bool:
    """Проверить длину сообщения Telegram."""

    return len(text.encode("utf-16-le")) // 2 <= TELEGRAM_MESSAGE_LIMIT
