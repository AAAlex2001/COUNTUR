from typing import Annotated

from fastapi import APIRouter, Depends

from app.stock_notifications.dependencies import (
    get_list_subscriptions_usecase,
    get_subscribe_usecase,
    get_unsubscribe_usecase,
)
from app.stock_notifications.usecases.list_stock_subscriptions import ListStockSubscriptionsUseCase
from app.stock_notifications.usecases.subscribe_to_stock import SubscribeToStockUseCase
from app.stock_notifications.usecases.unsubscribe_from_stock import UnsubscribeFromStockUseCase
from app.users.dependencies import CurrentUser

router = APIRouter(prefix="/stock-subscriptions", tags=["stock-subscriptions"])


@router.get("")
async def list_subscriptions(
    user: CurrentUser,
    usecase: Annotated[ListStockSubscriptionsUseCase, Depends(get_list_subscriptions_usecase)],
) -> list[int]:
    """Возвращает активные колокольчики вошедшего покупателя."""

    return await usecase.execute(user.id)


@router.put("/{product_id}", status_code=204)
async def subscribe(
    product_id: int,
    user: CurrentUser,
    usecase: Annotated[SubscribeToStockUseCase, Depends(get_subscribe_usecase)],
) -> None:
    """Включает разовое уведомление для покупателя."""

    await usecase.execute(user.id, product_id)


@router.delete("/{product_id}", status_code=204)
async def unsubscribe(
    product_id: int,
    user: CurrentUser,
    usecase: Annotated[UnsubscribeFromStockUseCase, Depends(get_unsubscribe_usecase)],
) -> None:
    """Отменяет уведомление для текущего аккаунта."""

    await usecase.execute(user.id, product_id)
