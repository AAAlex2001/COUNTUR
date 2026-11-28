from app.catalog.exceptions import ProductNotFoundError
from app.catalog.product_details import ReviewListSchema, ReviewSchema
from app.catalog.products_repo import ProductRepository
from app.catalog.reviews_repo import ReviewRepository


class GetProductReviewsUseCase:
    """Опубликованные отзывы товара, свежие первыми."""

    def __init__(self, products: ProductRepository, reviews: ReviewRepository) -> None:
        """Подключить товары, отзывы."""

        self.products = products
        self.reviews = reviews

    async def execute(self, slug: str, limit: int, offset: int) -> ReviewListSchema:
        """Опубликованные отзывы товара, свежие первыми."""

        product = await self.products.get_published(slug)
        if product is None:
            raise ProductNotFoundError(slug)

        items = await self.reviews.list_for_product(product.id, limit, offset)
        total = await self.reviews.count_for_product(product.id)

        return ReviewListSchema(
            reviews=[ReviewSchema.model_validate(item) for item in items],
            total=total,
        )
