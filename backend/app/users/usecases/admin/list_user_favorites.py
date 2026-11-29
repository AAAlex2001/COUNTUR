"""Сценарий избранного покупателя в админке."""

from app.catalog.schemas import ProductListOut
from app.favorites.repo import FavoriteRepository
from app.users.admin_repo import AdminUserRepository
from app.users.exceptions import UserNotFoundError


class ListUserFavoritesUseCase:
    """Показать избранное покупателя."""

    def __init__(self, favorites: FavoriteRepository, users: AdminUserRepository) -> None:
        """Подключить избранное и покупателей."""

        self.favorites = favorites
        self.users = users

    async def execute(self, user_id: int, limit: int, offset: int) -> ProductListOut:
        """Показать страницу избранного покупателя."""

        user = await self.users.get_by_id(user_id)
        if user is None:
            raise UserNotFoundError(user_id)

        products = await self.favorites.list_products(user.id, limit, offset)
        total = await self.favorites.count_products(user.id)

        return ProductListOut.from_products(products, total)
