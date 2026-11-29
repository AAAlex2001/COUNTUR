"""Сценарий админки: отзывы товара, включая скрытые."""

from app.catalog.admin_products_repo import AdminProductRepository
from app.catalog.admin_reviews_repo import AdminReviewRepository
from app.catalog.admin_schemas import AdminReviewListOut
from app.catalog.exceptions import ProductNotFoundError


class ListProductReviewsUseCase:
    """Отзывы товара, включая скрытые, свежие первыми."""

    def __init__(self, products: AdminProductRepository, reviews: AdminReviewRepository) -> None:
        """Подключить товары, отзывы."""

        self.products = products
        self.reviews = reviews

    async def execute(self, product_id: int, limit: int, offset: int) -> AdminReviewListOut:
        """Отзывы товара, включая скрытые, свежие первыми."""

        product = await self.products.get_by_id(product_id)
        if product is None:
            raise ProductNotFoundError(product_id)

        items = await self.reviews.list_for_product(product.id, limit, offset)
        total = await self.reviews.count_for_product(product.id)

        return AdminReviewListOut.from_reviews(items, total)
