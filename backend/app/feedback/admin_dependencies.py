"""Сборка сценариев обращений для панели управления."""

from typing import Annotated

from fastapi import Depends

from app.core.config import Settings, get_settings
from app.core.database import DatabaseSession
from app.core.mail import EmailClient
from app.feedback.admin_repo import AdminFeedbackRepository
from app.feedback.usecases.admin.delete_feedback import DeleteFeedbackUseCase
from app.feedback.usecases.admin.get_feedback import GetFeedbackUseCase
from app.feedback.usecases.admin.list_feedback import ListFeedbackUseCase
from app.feedback.usecases.admin.reply_to_feedback import ReplyToFeedbackUseCase


def get_list_feedback_usecase(db: DatabaseSession) -> ListFeedbackUseCase:
    """Собрать сценарий списка обращений."""

    return ListFeedbackUseCase(messages=AdminFeedbackRepository(db))


def get_feedback_usecase(db: DatabaseSession) -> GetFeedbackUseCase:
    """Собрать сценарий просмотра обращения."""

    return GetFeedbackUseCase(messages=AdminFeedbackRepository(db))


def get_delete_feedback_usecase(db: DatabaseSession) -> DeleteFeedbackUseCase:
    """Собрать сценарий удаления обращения."""

    return DeleteFeedbackUseCase(messages=AdminFeedbackRepository(db))


def get_reply_to_feedback_usecase(
    db: DatabaseSession,
    settings: Annotated[Settings, Depends(get_settings)],
) -> ReplyToFeedbackUseCase:
    """Собрать сценарий ответа на обращение."""

    return ReplyToFeedbackUseCase(
        messages=AdminFeedbackRepository(db),
        mail=EmailClient(settings),
    )
