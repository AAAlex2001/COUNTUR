"""Сборка сценариев подборок для сайта."""

from app.collections.repo import CollectionRepository
from app.collections.usecases.get_collection import GetCollectionUseCase
from app.collections.usecases.get_collections import GetCollectionsUseCase
from app.core.database import DatabaseSession


def get_collections_usecase(db: DatabaseSession) -> GetCollectionsUseCase:
    """Подборки с товарами."""

    return GetCollectionsUseCase(collections=CollectionRepository(db))


def get_collection_usecase(db: DatabaseSession) -> GetCollectionUseCase:
    """Одна подборка с товарами."""

    return GetCollectionUseCase(collections=CollectionRepository(db))
