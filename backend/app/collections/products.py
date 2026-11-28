from app.catalog.models import Product
from app.catalog.products_repo import ProductRepository
from app.collections.exceptions import UnknownProductError


async def load_products(products: ProductRepository, product_ids: list[int]) -> list[Product]:
    """Найти товары для подборки."""

    unique_ids = list(dict.fromkeys(product_ids))
    found = await products.list_by_ids(unique_ids)

    if len(found) != len(unique_ids):
        raise UnknownProductError("В подборке указан несуществующий товар")

    return found
