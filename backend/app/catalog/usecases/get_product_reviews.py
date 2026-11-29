"""Сценарий витрины: отзывы товара."""

from app.catalog.exceptions import ProductNotFoundError
from app.catalog.products_repo import ProductRepository
from app.catalog.reviews_repo import ReviewRepository
from app.catalog.schemas import ReviewListOut


class GetProductReviewsUseCase:
    """Опубликованные отзывы товара, свежие первыми."""

    def __init__(self, products: ProductRepository, reviews: ReviewRepository) -> None:
        """Подключить товары, отзывы."""

        self.products = products
        self.reviews = reviews

    async def execute(self, slug: str, limit: int, offset: int) -> ReviewListOut:
        """Опубликованные отзывы товара, свежие первыми."""

        product = await self.products.get_published(slug)
        if product is None:
            raise ProductNotFoundError(slug)

        items = await self.reviews.list_for_product(product.id, limit, offset)
        total = await self.reviews.count_for_product(product.id)

        return ReviewListOut.from_reviews(items, total)
