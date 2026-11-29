"""Адресаты ответов в таблице telegram_replies."""

from app.support.exceptions import ReplyStorageError
from app.support.models import TelegramReply
from sqlalchemy import select, update
from sqlalchemy.exc import SQLAlchemyError
from sqlalchemy.orm import Session, sessionmaker


class ReplyRepository:
    """Адресаты ответов поддержки."""

    def __init__(self, sessions: sessionmaker[Session]) -> None:
        """Подключить базу обращений."""

        self.sessions = sessions

    def add(self, request_id: str, chat_id: int) -> None:
        """Сохранить адресата обращения."""

        try:
            with self.sessions.begin() as session:
                session.add(TelegramReply(request_id=request_id, chat_id=chat_id))
        except SQLAlchemyError as error:
            raise ReplyStorageError("Не удалось сохранить обращение") from error

    def get_recipient(self, request_id: str) -> int | None:
        """Найти чат покупателя."""

        query = select(TelegramReply.chat_id).where(
            TelegramReply.request_id == request_id
        )
        try:
            with self.sessions() as session:
                return session.scalar(query)
        except SQLAlchemyError as error:
            raise ReplyStorageError("Не удалось найти адресата обращения") from error

    def close(self, request_id: str) -> None:
        """Закрыть обращение."""

        query = (
            update(TelegramReply)
            .where(TelegramReply.request_id == request_id)
            .values(chat_id=None)
        )
        try:
            with self.sessions.begin() as session:
                session.execute(query)
        except SQLAlchemyError as error:
            raise ReplyStorageError("Не удалось закрыть обращение") from error
