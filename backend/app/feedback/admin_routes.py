"""Обращения покупателей в панели управления."""

from typing import Annotated

from fastapi import APIRouter, Depends, Query, status

from app.admin.dependencies import require_admin
from app.feedback.admin_dependencies import (
    get_delete_feedback_usecase,
    get_feedback_usecase,
    get_list_feedback_usecase,
    get_reply_to_feedback_usecase,
)
from app.feedback.admin_schemas import AdminFeedbackListOut, AdminFeedbackOut, AdminFeedbackReplyIn
from app.feedback.models import FeedbackStatus
from app.feedback.usecases.admin.delete_feedback import DeleteFeedbackUseCase
from app.feedback.usecases.admin.get_feedback import GetFeedbackUseCase
from app.feedback.usecases.admin.list_feedback import ListFeedbackUseCase
from app.feedback.usecases.admin.reply_to_feedback import ReplyToFeedbackUseCase

router = APIRouter(
    prefix="/admin/feedback",
    tags=["admin: feedback"],
    dependencies=[Depends(require_admin)],
)


@router.get("")
async def list_feedback(
    usecase: Annotated[ListFeedbackUseCase, Depends(get_list_feedback_usecase)],
    message_status: Annotated[
        FeedbackStatus | None, Query(alias="status", description="Статус")
    ] = None,
    limit: Annotated[int, Query(ge=1, le=100)] = 20,
    offset: Annotated[int, Query(ge=0)] = 0,
) -> AdminFeedbackListOut:
    """Показать обращения."""

    return await usecase.execute(message_status, limit, offset)


@router.get("/{message_id}")
async def get_feedback(
    message_id: int,
    usecase: Annotated[GetFeedbackUseCase, Depends(get_feedback_usecase)],
) -> AdminFeedbackOut:
    """Показать обращение."""

    return await usecase.execute(message_id)


@router.delete("/{message_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_feedback(
    message_id: int,
    usecase: Annotated[DeleteFeedbackUseCase, Depends(get_delete_feedback_usecase)],
) -> None:
    """Удалить обращение."""

    await usecase.execute(message_id)


@router.post("/{message_id}/reply")
async def reply_to_feedback(
    message_id: int,
    payload: AdminFeedbackReplyIn,
    usecase: Annotated[ReplyToFeedbackUseCase, Depends(get_reply_to_feedback_usecase)],
) -> AdminFeedbackOut:
    """Ответить на обращение письмом на email отправителя."""

    return await usecase.execute(message_id, payload)
