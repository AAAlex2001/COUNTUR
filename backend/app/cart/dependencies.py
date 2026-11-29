"""Сборка сценариев корзины."""

from app.cart.repo import CartRepository
from app.cart.usecases.add_cart_item import AddCartItemUseCase
from app.cart.usecases.clear_cart import ClearCartUseCase
from app.cart.usecases.get_cart import GetCartUseCase
from app.cart.usecases.remove_cart_item import RemoveCartItemUseCase
from app.cart.usecases.set_cart_item_quantity import SetCartItemQuantityUseCase
from app.catalog.products_repo import ProductRepository
from app.core.database import DatabaseSession


def get_add_item_usecase(db: DatabaseSession) -> AddCartItemUseCase:
    """Сценарий добавления товара в корзину."""

    return AddCartItemUseCase(
        cart=CartRepository(db),
        products=ProductRepository(db),
    )


def get_set_quantity_usecase(db: DatabaseSession) -> SetCartItemQuantityUseCase:
    """Сценарий изменения количества."""

    return SetCartItemQuantityUseCase(cart=CartRepository(db))


def get_remove_item_usecase(db: DatabaseSession) -> RemoveCartItemUseCase:
    """Сценарий удаления товара из корзины."""

    return RemoveCartItemUseCase(cart=CartRepository(db))


def get_cart_usecase(db: DatabaseSession) -> GetCartUseCase:
    """Показать корзину."""

    return GetCartUseCase(cart=CartRepository(db))


def get_clear_cart_usecase(db: DatabaseSession) -> ClearCartUseCase:
    """Очистить корзину."""

    return ClearCartUseCase(cart=CartRepository(db))
