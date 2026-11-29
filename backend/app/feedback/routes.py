"""Приём обращений со страницы контактов."""

from typing import Annotated

from fastapi import APIRouter, Depends, status

from app.feedback.dependencies import get_create_feedback_usecase
from app.feedback.schemas import FeedbackCreatedOut, FeedbackCreateIn
from app.feedback.usecases.create_feedback import CreateFeedbackUseCase

router = APIRouter(prefix="/feedback", tags=["feedback"])


@router.post("", status_code=status.HTTP_201_CREATED)
async def create_feedback(
    payload: FeedbackCreateIn,
    usecase: Annotated[CreateFeedbackUseCase, Depends(get_create_feedback_usecase)],
) -> FeedbackCreatedOut:
    """Принять обращение со страницы контактов."""

    return await usecase.execute(payload)
