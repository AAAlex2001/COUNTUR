from sqlalchemy import and_, func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.catalog.models import Category, Product, PublicationStatus


class CategoryRepository:
    """Категории каталога."""

    def __init__(self, db: AsyncSession) -> None:
        """Подключить базу данных."""

        self.db = db

    async def list_with_counts(self) -> list[tuple[Category, int]]:
        """Все категории по порядку и число опубликованных товаров в каждой."""

        stmt = (
            select(Category, func.count(Product.id))
            .outerjoin(
                Product,
                and_(
                    Product.category_id == Category.id,
                    Product.status == PublicationStatus.PUBLISHED,
                ),
            )
            .group_by(Category.id)
            .order_by(Category.sort_order, Category.name)
        )
        result = await self.db.execute(stmt)

        return [(category, count) for category, count in result.all()]

    async def get_by_slug(self, slug: str) -> Category | None:
        """Категория по адресу или None."""

        stmt = select(Category).where(Category.slug == slug)
        result = await self.db.execute(stmt)

        return result.scalar_one_or_none()
