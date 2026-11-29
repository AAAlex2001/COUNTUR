"""Позиции в корзине покупателя."""

from sqlalchemy import delete, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.cart.models import CartItem
from app.catalog.models import Product, PublicationStatus
from app.users.models import User


class CartRepository:
    """Чтение и изменение корзины."""

    def __init__(self, db: AsyncSession) -> None:
        """Подключить базу данных."""

        self.db = db

    async def lock_cart(self, user_id: int) -> User:
        """Заблокировать корзину покупателя до конца транзакции и вернуть покупателя.

        Запросы одного покупателя к корзине и оформление заказа идут по очереди:
        без этого двойное добавление падает на уникальности или теряет количество.
        """

        query = (
            select(User)
            .where(User.id == user_id)
            .with_for_update(key_share=True)
            .execution_options(populate_existing=True)
        )
        return (await self.db.scalars(query)).one()

    async def list_items(self, user_id: int) -> list[CartItem]:
        """Получить товары корзины."""

        query = (
            select(CartItem)
            .join(Product, Product.id == CartItem.product_id)
            .where(CartItem.user_id == user_id, Product.status == PublicationStatus.PUBLISHED)
            .order_by(CartItem.created_at, CartItem.id)
        )
        return list(await self.db.scalars(query))

    async def get_item(self, user_id: int, product_id: int) -> CartItem | None:
        """Позиция с этим товаром в корзине покупателя или None."""

        query = select(CartItem).where(
            CartItem.user_id == user_id, CartItem.product_id == product_id
        )
        return await self.db.scalar(query)

    async def save_item(self, item: CartItem) -> None:
        """Сохранить позицию корзины."""

        self.db.add(item)
        await self.db.commit()

    async def remove(self, item: CartItem) -> None:
        """Удалить позицию."""

        await self.db.delete(item)
        await self.db.commit()

    async def remove_items(self, user_id: int) -> None:
        """Удалить позиции покупателя без сохранения: заказ сохраняет их вместе с собой."""

        query = delete(CartItem).where(CartItem.user_id == user_id)
        await self.db.execute(query)

    async def clear(self, user_id: int) -> None:
        """Удалить позиции покупателя и сохранить."""

        await self.remove_items(user_id)
        await self.db.commit()
