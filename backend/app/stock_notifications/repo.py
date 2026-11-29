"""Подписки на поступление товаров."""

from datetime import datetime

from sqlalchemy import delete, func, select
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.ext.asyncio import AsyncSession

from app.catalog.models import Availability, Product, PublicationStatus
from app.stock_notifications.models import StockSubscription
from app.users.models import User


class StockSubscriptionRepository:
    """Чтение и изменение подписок на поступление товаров."""

    def __init__(self, db: AsyncSession) -> None:
        """Подключить базу данных."""

        self.db = db

    async def list_product_ids(self, user_id: int) -> list[int]:
        """Получить ID товаров, на которые подписан покупатель."""

        query = select(StockSubscription.product_id).where(StockSubscription.user_id == user_id)
        return list(await self.db.scalars(query))

    async def add(self, user_id: int, product_id: int) -> None:
        """Добавить подписку; повторный запрос не создаёт вторую."""

        query = (
            insert(StockSubscription)
            .values(user_id=user_id, product_id=product_id)
            .on_conflict_do_nothing()
        )
        await self.db.execute(query)
        await self.db.commit()

    async def remove(self, user_id: int, product_id: int) -> None:
        """Удалить подписку покупателя на товар."""

        query = delete(StockSubscription).where(
            StockSubscription.user_id == user_id,
            StockSubscription.product_id == product_id,
        )
        await self.db.execute(query)
        await self.db.commit()

    async def lock_next_ready(self) -> StockSubscription | None:
        """Заблокировать самую старую подписку на товар, который снова в продаже, или None.

        Занятые другим обработчиком подписки пропускаются, поэтому письмо не уходит дважды.
        """

        query = (
            select(StockSubscription)
            .join(Product)
            .where(
                Product.status == PublicationStatus.PUBLISHED,
                Product.availability == Availability.IN_STOCK,
                StockSubscription.next_attempt_at <= func.now(),
            )
            .order_by(StockSubscription.next_attempt_at)
            .limit(1)
            .with_for_update(of=StockSubscription, skip_locked=True)
        )
        return await self.db.scalar(query)

    async def get_recipient_email(self, user_id: int) -> str:
        """Получить адрес подписчика."""

        query = select(User.email).where(User.id == user_id)
        return (await self.db.scalars(query)).one()

    async def get_product(self, product_id: int) -> Product:
        """Получить товар подписки: его название и адрес нужны для письма."""

        query = select(Product).where(Product.id == product_id)
        return (await self.db.scalars(query)).one()

    async def postpone(self, subscription: StockSubscription, next_attempt_at: datetime) -> None:
        """Отложить письмо до следующей попытки и сохранить."""

        subscription.next_attempt_at = next_attempt_at
        await self.db.commit()

    async def delete(self, subscription: StockSubscription) -> None:
        """Удалить подписку после отправки письма и сохранить."""

        await self.db.delete(subscription)
        await self.db.commit()
