"""Заказы покупателя в базе."""

from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.orders.models import Order


class OrderRepository:
    """Заказы покупателей."""

    def __init__(self, db: AsyncSession) -> None:
        """Подключить хранилище заказов."""

        self.db = db

    async def add(self, order: Order) -> None:
        """Добавить заказ в базу и получить его номер."""

        self.db.add(order)
        await self.db.flush()

    async def get_for_user(self, order_id: int, user_id: int) -> Order | None:
        """Найти заказ покупателя."""

        query = select(Order).where(Order.id == order_id, Order.user_id == user_id)
        return await self.db.scalar(query)

    async def save(self, order: Order) -> Order:
        """Перечитать заказ с датами из базы и зафиксировать транзакцию."""

        query = select(Order).where(Order.id == order.id).execution_options(populate_existing=True)
        saved_order = (await self.db.scalars(query)).one()
        await self.db.commit()
        return saved_order

    async def list_for_user(self, user_id: int, limit: int, offset: int) -> list[Order]:
        """Получить заказы покупателя."""

        query = (
            select(Order)
            .where(Order.user_id == user_id)
            .order_by(Order.created_at.desc(), Order.id.desc())
            .limit(limit)
            .offset(offset)
        )
        return list(await self.db.scalars(query))

    async def count_for_user(self, user_id: int) -> int:
        """Посчитать заказы покупателя."""

        query = select(func.count()).select_from(Order).where(Order.user_id == user_id)
        return await self.db.scalar(query) or 0
