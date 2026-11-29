"""Сборка сценария приёма обращения."""

from app.core.database import DatabaseSession
from app.feedback.repo import FeedbackRepository
from app.feedback.usecases.create_feedback import CreateFeedbackUseCase


def get_create_feedback_usecase(db: DatabaseSession) -> CreateFeedbackUseCase:
    """Подготовить приём обращения."""

    return CreateFeedbackUseCase(messages=FeedbackRepository(db))
