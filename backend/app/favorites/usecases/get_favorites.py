"""Сценарий просмотра избранного."""

from app.catalog.schemas import ProductListOut
from app.favorites.repo import FavoriteRepository


class GetFavoritesUseCase:
    """Показать избранное."""

    def __init__(self, favorites: FavoriteRepository) -> None:
        """Подключить избранное."""

        self.favorites = favorites

    async def execute(self, user_id: int, limit: int, offset: int) -> ProductListOut:
        """Показать избранное."""

        products = await self.favorites.list_products(user_id, limit, offset)
        total = await self.favorites.count_products(user_id)

        return ProductListOut.from_products(products, total)
