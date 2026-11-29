"""Сборка сценариев избранного."""

from app.catalog.products_repo import ProductRepository
from app.core.database import DatabaseSession
from app.favorites.repo import FavoriteRepository
from app.favorites.usecases.add_favorite import AddFavoriteUseCase
from app.favorites.usecases.get_favorites import GetFavoritesUseCase
from app.favorites.usecases.remove_favorite import RemoveFavoriteUseCase


def get_add_favorite_usecase(db: DatabaseSession) -> AddFavoriteUseCase:
    """Сценарий добавления в избранное."""

    return AddFavoriteUseCase(
        favorites=FavoriteRepository(db),
        products=ProductRepository(db),
    )


def get_remove_favorite_usecase(db: DatabaseSession) -> RemoveFavoriteUseCase:
    """Сценарий удаления из избранного."""

    return RemoveFavoriteUseCase(favorites=FavoriteRepository(db))


def get_favorites_usecase(db: DatabaseSession) -> GetFavoritesUseCase:
    """Показать избранное."""

    return GetFavoritesUseCase(favorites=FavoriteRepository(db))
