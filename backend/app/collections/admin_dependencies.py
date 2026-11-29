"""Сборка сценариев подборок для админки."""

from app.catalog.products_repo import ProductRepository
from app.collections.admin_repo import AdminCollectionRepository
from app.collections.usecases.admin.create_collection import CreateCollectionUseCase
from app.collections.usecases.admin.delete_collection import DeleteCollectionUseCase
from app.collections.usecases.admin.get_collection import GetCollectionUseCase
from app.collections.usecases.admin.list_collections import ListCollectionsUseCase
from app.collections.usecases.admin.update_collection import UpdateCollectionUseCase
from app.core.database import DatabaseSession


def get_list_collections_usecase(db: DatabaseSession) -> ListCollectionsUseCase:
    """Все подборки, включая выключенные."""

    return ListCollectionsUseCase(collections=AdminCollectionRepository(db))


def get_collection_usecase(db: DatabaseSession) -> GetCollectionUseCase:
    """Подборка для редактирования."""

    return GetCollectionUseCase(collections=AdminCollectionRepository(db))


def get_create_collection_usecase(db: DatabaseSession) -> CreateCollectionUseCase:
    """Создать подборку с заданным составом."""

    return CreateCollectionUseCase(
        collections=AdminCollectionRepository(db),
        products=ProductRepository(db),
    )


def get_update_collection_usecase(db: DatabaseSession) -> UpdateCollectionUseCase:
    """Частично обновить подборку: настройки показа и состав."""

    return UpdateCollectionUseCase(
        collections=AdminCollectionRepository(db),
        products=ProductRepository(db),
    )


def get_delete_collection_usecase(db: DatabaseSession) -> DeleteCollectionUseCase:
    """Удаление подборки."""

    return DeleteCollectionUseCase(collections=AdminCollectionRepository(db))
