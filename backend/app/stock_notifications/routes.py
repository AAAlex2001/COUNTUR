"""HTTP-маршруты подписки на поступление."""

from typing import Annotated

from fastapi import APIRouter, Depends, status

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
    """Показать ID товаров, на которые подписан покупатель."""

    return await usecase.execute(user.id)


@router.put("/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
async def subscribe(
    product_id: int,
    user: CurrentUser,
    usecase: Annotated[SubscribeToStockUseCase, Depends(get_subscribe_usecase)],
) -> None:
    """Подписаться на разовое письмо о поступлении товара."""

    await usecase.execute(user.id, product_id)


@router.delete("/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
async def unsubscribe(
    product_id: int,
    user: CurrentUser,
    usecase: Annotated[UnsubscribeFromStockUseCase, Depends(get_unsubscribe_usecase)],
) -> None:
    """Отменить подписку на поступление товара."""

    await usecase.execute(user.id, product_id)
