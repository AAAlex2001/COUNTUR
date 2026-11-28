from app.catalog.product_details import ProductCardSchema, ProductListSchema
from app.favorites.repo import FavoriteRepository


class GetFavoritesUseCase:
    """Показать избранное."""

    def __init__(self, favorites: FavoriteRepository) -> None:
        """Подключить избранное."""

        self.favorites = favorites

    async def execute(self, user_id: int, limit: int, offset: int) -> ProductListSchema:
        """Показать избранное."""

        products = await self.favorites.list_products(user_id, limit, offset)
        total = await self.favorites.count_products(user_id)

        return ProductListSchema(
            products=[ProductCardSchema.model_validate(product) for product in products],
            total=total,
        )
