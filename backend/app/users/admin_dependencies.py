"""Сборка сценариев админки покупателей."""

from app.cart.admin_repo import AdminCartRepository
from app.core.database import DatabaseSession
from app.favorites.repo import FavoriteRepository
from app.orders.admin_repo import AdminOrderRepository
from app.users.admin_repo import AdminUserRepository
from app.users.usecases.admin.get_user import GetUserUseCase
from app.users.usecases.admin.get_user_cart import GetUserCartUseCase
from app.users.usecases.admin.list_user_favorites import ListUserFavoritesUseCase
from app.users.usecases.admin.list_user_orders import ListUserOrdersUseCase
from app.users.usecases.admin.list_users import ListUsersUseCase


def get_list_users_usecase(db: DatabaseSession) -> ListUsersUseCase:
    """Собрать сценарий списка покупателей."""

    return ListUsersUseCase(users=AdminUserRepository(db))


def get_user_usecase(db: DatabaseSession) -> GetUserUseCase:
    """Собрать сценарий карточки покупателя."""

    return GetUserUseCase(users=AdminUserRepository(db))


def get_user_cart_usecase(db: DatabaseSession) -> GetUserCartUseCase:
    """Собрать сценарий корзины покупателя."""

    return GetUserCartUseCase(
        cart=AdminCartRepository(db),
        users=AdminUserRepository(db),
    )


def get_list_user_favorites_usecase(db: DatabaseSession) -> ListUserFavoritesUseCase:
    """Собрать сценарий избранного покупателя."""

    return ListUserFavoritesUseCase(
        favorites=FavoriteRepository(db),
        users=AdminUserRepository(db),
    )


def get_list_user_orders_usecase(db: DatabaseSession) -> ListUserOrdersUseCase:
    """Собрать сценарий заказов покупателя."""

    return ListUserOrdersUseCase(
        orders=AdminOrderRepository(db),
        users=AdminUserRepository(db),
    )
