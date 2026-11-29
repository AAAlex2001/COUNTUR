"""Сценарий создания подборки."""

from app.catalog.products_repo import ProductRepository
from app.collections.admin_repo import AdminCollectionRepository
from app.collections.admin_schemas import AdminCollectionCreateIn, AdminCollectionOut
from app.collections.exceptions import UnknownProductError
from app.collections.models import Collection
from app.core.slugs import make_slug


class CreateCollectionUseCase:
    """Создать подборку с заданным составом. Без slug он составляется из названия."""

    def __init__(self, collections: AdminCollectionRepository, products: ProductRepository) -> None:
        """Подключить подборки, товары."""

        self.collections = collections
        self.products = products

    async def execute(self, payload: AdminCollectionCreateIn) -> AdminCollectionOut:
        """Проверить товары, создать подборку и вернуть её."""

        product_ids = set(payload.product_ids)
        products = await self.products.list_by_ids(list(product_ids))

        if len(products) != len(product_ids):
            raise UnknownProductError("В подборке указан несуществующий товар")

        collection = Collection(
            slug=payload.slug or make_slug(payload.title),
            title=payload.title,
            description=payload.description,
            show_on_home=payload.show_on_home,
            show_in_catalog=payload.show_in_catalog,
            is_active=payload.is_active,
            sort_order=payload.sort_order,
            products=products,
        )
        collection = await self.collections.add(collection)

        return AdminCollectionOut.from_collection(collection)
