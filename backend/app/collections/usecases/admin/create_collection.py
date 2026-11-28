from app.catalog.products_repo import ProductRepository
from app.collections.admin_repo import AdminCollectionRepository
from app.collections.admin_schemas import CollectionAdminSchema, CollectionCreateSchema
from app.collections.models import Collection
from app.collections.products import load_products
from app.core.slugs import make_slug


class CreateCollectionUseCase:
    """Создать подборку с заданным составом. Без slug он составляется из названия."""

    def __init__(self, collections: AdminCollectionRepository, products: ProductRepository) -> None:
        """Подключить подборки, товары."""

        self.collections = collections
        self.products = products

    async def execute(self, payload: CollectionCreateSchema) -> CollectionAdminSchema:
        """Вернуть сохранённую подборку."""

        products = await load_products(self.products, payload.product_ids)
        slug = payload.slug or make_slug(payload.title)

        collection = Collection(
            slug=slug,
            title=payload.title,
            description=payload.description,
            show_on_home=payload.show_on_home,
            show_in_catalog=payload.show_in_catalog,
            is_active=payload.is_active,
            sort_order=payload.sort_order,
            products=products,
        )

        collection = await self.collections.add(collection)

        return CollectionAdminSchema.model_validate(collection)
