"""Чтение корзин покупателей для панели управления."""

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.cart.models import CartItem
from app.catalog.models import Product, PublicationStatus


class AdminCartRepository:
    """Корзины покупателей в панели управления."""

    def __init__(self, db: AsyncSession) -> None:
        """Подключить базу данных."""

        self.db = db

    async def page_items(self, user_id: int, limit: int, offset: int) -> list[CartItem]:
        """Получить страницу корзины."""

        query = (
            select(CartItem)
            .join(Product, Product.id == CartItem.product_id)
            .where(CartItem.user_id == user_id, Product.status == PublicationStatus.PUBLISHED)
            .order_by(CartItem.created_at, CartItem.id)
            .limit(limit)
            .offset(offset)
        )
        return list(await self.db.scalars(query))

    async def count_items(self, user_id: int) -> int:
        """Посчитать позиции корзины."""

        query = (
            select(func.count())
            .select_from(CartItem)
            .join(Product, Product.id == CartItem.product_id)
            .where(CartItem.user_id == user_id, Product.status == PublicationStatus.PUBLISHED)
        )
        return await self.db.scalar(query) or 0
