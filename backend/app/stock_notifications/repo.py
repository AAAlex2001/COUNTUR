from sqlalchemy import delete, func, select
from sqlalchemy.dialects.postgresql import insert
from sqlalchemy.ext.asyncio import AsyncSession

from app.catalog.models import Availability, Product, PublicationStatus
from app.stock_notifications.models import StockSubscription
from app.users.models import User


class StockSubscriptionRepository:
    """Читает и сохраняет подписки на поступление товаров."""

    def __init__(self, db: AsyncSession) -> None:
        """Подключить хранилище подписок."""

        self.db = db

    async def list_product_ids(self, user_id: int) -> list[int]:
        """Возвращает товары с активной подпиской покупателя."""

        query = select(StockSubscription.product_id).where(StockSubscription.user_id == user_id)
        return list(await self.db.scalars(query))

    async def add(self, user_id: int, product_id: int) -> None:
        """Создаёт одну подписку даже при повторном запросе."""

        query = insert(StockSubscription).values(user_id=user_id, product_id=product_id)
        await self.db.execute(query.on_conflict_do_nothing())
        await self.db.commit()

    async def remove(self, user_id: int, product_id: int) -> None:
        """Удаляет подписку только у указанного покупателя."""

        query = delete(StockSubscription).where(
            StockSubscription.user_id == user_id,
            StockSubscription.product_id == product_id,
        )
        await self.db.execute(query)
        await self.db.commit()

    async def next_subscription(self) -> StockSubscription | None:
        """Выбрать подписку на товар, который появился в продаже."""

        ready = (
            select(StockSubscription)
            .join(Product)
            .where(
                Product.status == PublicationStatus.PUBLISHED,
                Product.availability == Availability.IN_STOCK,
                StockSubscription.next_attempt_at <= func.now(),
            )
        )
        oldest = ready.order_by(StockSubscription.next_attempt_at).limit(1)
        return await self.db.scalar(oldest.with_for_update(of=StockSubscription, skip_locked=True))

    async def recipient_email(self, user_id: int) -> str:
        """Получить адрес подписчика."""

        result = await self.db.execute(select(User.email).where(User.id == user_id))
        return result.scalar_one()

    async def product_details(self, product_id: int) -> tuple[str, str]:
        """Получить название и адрес товара для письма."""

        query = select(Product.name, Product.slug).where(Product.id == product_id)
        name, slug = (await self.db.execute(query)).one()
        return name, slug

    async def mark_notified(self, subscription: StockSubscription) -> None:
        """Закрыть подписку после отправки письма."""

        await self.db.delete(subscription)
