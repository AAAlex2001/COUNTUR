"""Точка входа бота поддержки."""

import logging
import signal

from app.core.config import BotSettings
from app.core.database import create_bot_engine
from app.core.polling import TelegramPolling
from app.support.dependencies import build_handlers
from app.support.repo import ReplyRepository
from sqlalchemy.orm import sessionmaker
from telebot import TeleBot, apihelper


def create_bot(settings: BotSettings) -> TeleBot:
    """Настроить подключение бота к Telegram."""

    proxy_url = settings.telegram_proxy_url.get_secret_value()
    apihelper.proxy = {"https": proxy_url} if proxy_url else None

    return TeleBot(settings.telegram_bot_token.get_secret_value(), threaded=False)


def main() -> None:
    """Запустить поддержку магазина."""

    logging.basicConfig(level=logging.INFO)
    settings = BotSettings()
    engine = create_bot_engine(settings.database_url)
    bot = create_bot(settings)
    replies = ReplyRepository(sessionmaker(engine))
    handlers = build_handlers(
        bot=bot, owner_chat_id=settings.admin_chat_id, replies=replies
    )
    handlers.register()

    polling = TelegramPolling(bot)
    signal.signal(signal.SIGTERM, polling.stop)
    signal.signal(signal.SIGINT, polling.stop)
    try:
        polling.run()
    finally:
        engine.dispose()


if __name__ == "__main__":
    main()
