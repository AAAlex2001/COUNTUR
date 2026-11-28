from typing import Annotated

from fastapi import Depends

from app.core.config import Settings, get_settings
from app.core.database import DatabaseSession
from app.core.mail import EmailClient
from app.feedback.admin_repo import AdminFeedbackRepository
from app.feedback.usecases.admin.delete_feedback import DeleteFeedbackUseCase
from app.feedback.usecases.admin.get_feedback import GetFeedbackUseCase
from app.feedback.usecases.admin.list_feedback import ListFeedbackUseCase
from app.feedback.usecases.admin.reply_feedback import ReplyFeedbackUseCase


def get_list_feedback_usecase(db: DatabaseSession) -> ListFeedbackUseCase:
    """Показать обращения."""

    return ListFeedbackUseCase(messages=AdminFeedbackRepository(db))


def get_feedback_usecase(db: DatabaseSession) -> GetFeedbackUseCase:
    """Показать обращение."""

    return GetFeedbackUseCase(messages=AdminFeedbackRepository(db))


def get_delete_feedback_usecase(db: DatabaseSession) -> DeleteFeedbackUseCase:
    """Удалить обращение."""

    return DeleteFeedbackUseCase(messages=AdminFeedbackRepository(db))


def get_reply_usecase(
    db: DatabaseSession,
    settings: Annotated[Settings, Depends(get_settings)],
) -> ReplyFeedbackUseCase:
    """Сценарий ответа на обращение."""

    return ReplyFeedbackUseCase(
        messages=AdminFeedbackRepository(db),
        mail=EmailClient(settings),
    )
