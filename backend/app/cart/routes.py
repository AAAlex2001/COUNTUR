"""HTTP-маршруты корзины покупателя."""

from typing import Annotated

from fastapi import APIRouter, Depends, status

from app.cart.dependencies import (
    get_add_item_usecase,
    get_cart_usecase,
    get_clear_cart_usecase,
    get_remove_item_usecase,
    get_set_quantity_usecase,
)
from app.cart.schemas import CartItemAddIn, CartItemQuantityIn, CartOut
from app.cart.usecases.add_cart_item import AddCartItemUseCase
from app.cart.usecases.clear_cart import ClearCartUseCase
from app.cart.usecases.get_cart import GetCartUseCase
from app.cart.usecases.remove_cart_item import RemoveCartItemUseCase
from app.cart.usecases.set_cart_item_quantity import SetCartItemQuantityUseCase
from app.users.dependencies import CurrentUser

router = APIRouter(prefix="/cart", tags=["cart"])


@router.get("")
async def get_cart(
    user: CurrentUser,
    usecase: Annotated[GetCartUseCase, Depends(get_cart_usecase)],
) -> CartOut:
    """Показать корзину."""

    return await usecase.execute(user.id)


@router.post("/items")
async def add_item(
    payload: CartItemAddIn,
    user: CurrentUser,
    usecase: Annotated[AddCartItemUseCase, Depends(get_add_item_usecase)],
) -> CartOut:
    """Добавить товар в корзину. Повторное добавление увеличивает количество."""

    return await usecase.execute(user.id, payload.product_id, payload.quantity)


@router.patch("/items/{product_id}")
async def set_item_quantity(
    product_id: int,
    payload: CartItemQuantityIn,
    user: CurrentUser,
    usecase: Annotated[SetCartItemQuantityUseCase, Depends(get_set_quantity_usecase)],
) -> CartOut:
    """Изменить количество товара в корзине."""

    return await usecase.execute(user.id, product_id, payload.quantity)


@router.delete("/items/{product_id}")
async def remove_item(
    product_id: int,
    user: CurrentUser,
    usecase: Annotated[RemoveCartItemUseCase, Depends(get_remove_item_usecase)],
) -> CartOut:
    """Удалить товар из корзины."""

    return await usecase.execute(user.id, product_id)


@router.delete("", status_code=status.HTTP_204_NO_CONTENT)
async def clear_cart(
    user: CurrentUser,
    usecase: Annotated[ClearCartUseCase, Depends(get_clear_cart_usecase)],
) -> None:
    """Очистить корзину."""

    await usecase.execute(user.id)
