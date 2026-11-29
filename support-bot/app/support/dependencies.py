"""Сборка обработчиков поддержки."""

from app.support.handlers import SupportHandlers
from app.support.reply_dialog import ReplyDialog
from app.support.repo import ReplyRepository
from app.support.request_dialog import RequestDialog
from app.support.telegram_delivery import TelegramDelivery
from app.support.usecases.forward_request import ForwardRequestUseCase
from app.support.usecases.reply_to_request import ReplyToRequestUseCase
from telebot import TeleBot


def build_handlers(
    bot: TeleBot, owner_chat_id: int, replies: ReplyRepository
) -> SupportHandlers:
    """Собрать обработчики поддержки."""

    delivery = TelegramDelivery(bot, owner_chat_id)
    forward = ForwardRequestUseCase(delivery, replies)
    send_reply = ReplyToRequestUseCase(delivery, replies)

    return SupportHandlers(
        bot=bot,
        owner_chat_id=owner_chat_id,
        requests=RequestDialog(forward=forward),
        replies=ReplyDialog(bot, replies, send_reply),
    )
