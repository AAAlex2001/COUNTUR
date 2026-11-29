"""Сценарий изменения подборки."""

from app.catalog.products_repo import ProductRepository
from app.collections.admin_repo import AdminCollectionRepository
from app.collections.admin_schemas import AdminCollectionOut, AdminCollectionUpdateIn
from app.collections.exceptions import CollectionNotFoundError, UnknownProductError


class UpdateCollectionUseCase:
    """Частично обновить подборку: настройки показа и состав."""

    def __init__(self, collections: AdminCollectionRepository, products: ProductRepository) -> None:
        """Подключить подборки, товары."""

        self.collections = collections
        self.products = products

    async def execute(
        self, collection_id: int, payload: AdminCollectionUpdateIn
    ) -> AdminCollectionOut:
        """Изменить переданные поля и состав подборки, вернуть её."""

        collection = await self.collections.lock_by_id(collection_id)
        if collection is None:
            raise CollectionNotFoundError(collection_id)

        if payload.product_ids is not None:
            product_ids = set(payload.product_ids)
            products = await self.products.list_by_ids(list(product_ids))

            if len(products) != len(product_ids):
                raise UnknownProductError("В подборке указан несуществующий товар")
            collection.products = products

        if payload.slug is not None:
            await self.collections.change_slug(collection, payload.slug)

        if payload.title is not None:
            collection.title = payload.title
        # Описание можно стереть, передав null, поэтому проверяется само наличие поля.
        if "description" in payload.model_fields_set:
            collection.description = payload.description
        if payload.show_on_home is not None:
            collection.show_on_home = payload.show_on_home
        if payload.show_in_catalog is not None:
            collection.show_in_catalog = payload.show_in_catalog
        if payload.is_active is not None:
            collection.is_active = payload.is_active
        if payload.sort_order is not None:
            collection.sort_order = payload.sort_order

        collection = await self.collections.save(collection)

        return AdminCollectionOut.from_collection(collection)
