"""Репозитории в памяти для тестов сценариев без БД."""

from datetime import UTC, datetime
from decimal import Decimal

from app.cart.models import CartItem
from app.catalog.models import Availability, Category, Product, PublicationStatus
from app.orders.models import Order
from app.users.models import User


def make_product(
    product_id: int,
    price: str = "1000",
    stock_quantity: int | None = None,
    availability: str = Availability.IN_STOCK,
    status: str = PublicationStatus.PUBLISHED,
) -> Product:
    """Товар в памяти с нужными для сценариев полями."""

    return Product(
        id=product_id,
        slug=f"product-{product_id}",
        category=Category(id=1, slug="test", name="Категория"),
        category_id=1,
        is_hit=False,
        reviews_count=0,
        sort_order=0,
        created_at=datetime.now(UTC),
        updated_at=datetime.now(UTC),
        name=f"Товар {product_id}",
        sku=f"SKU-{product_id}",
        price=Decimal(price),
        highlights=[],
        stock_quantity=stock_quantity,
        availability=availability,
        status=status,
    )


class FakeProductRepository:
    """Товары в словаре по id."""

    def __init__(self, products: list[Product]) -> None:
        """Разложить товары по id."""

        self.items = {product.id: product for product in products}

    async def get_published_by_id(self, product_id: int) -> Product | None:
        """Найти опубликованный товар по id."""

        product = self.items.get(product_id)
        if product is None or product.status != PublicationStatus.PUBLISHED:
            return None

        return product

    async def lock_for_stock(self, product_ids: list[int]) -> dict[int, Product]:
        """Вернуть товары по id без блокировки: в памяти гонок нет."""

        products = await self.list_by_ids(product_ids)
        return {product.id: product for product in products}

    async def list_by_ids(self, product_ids: list[int]) -> list[Product]:
        """Найти товары по id, пропустив неизвестные."""

        known_ids = [product_id for product_id in product_ids if product_id in self.items]
        return [self.items[product_id] for product_id in known_ids]


class FakeCartRepository:
    """Позиции корзин в списке. Товар к позиции подставляется из репозитория товаров."""

    def __init__(self, products: FakeProductRepository) -> None:
        """Запомнить репозиторий товаров и начать с пустых корзин."""

        self.products = products
        self.items: list[CartItem] = []

    async def lock_cart(self, user_id: int) -> User:
        """Вернуть покупателя без блокировки: в памяти гонок нет."""

        return User(id=user_id, notify_orders=True)

    def put(self, user_id: int, product_id: int, quantity: int) -> None:
        """Положить позицию напрямую, минуя сценарии."""

        item = CartItem(user_id=user_id, product_id=product_id, quantity=quantity)
        item.product = self.products.items[product_id]
        self.items.append(item)

    async def list_items(self, user_id: int) -> list[CartItem]:
        """Позиции корзины покупателя с опубликованными товарами."""

        return [
            item
            for item in self.items
            if item.user_id == user_id and item.product.status == PublicationStatus.PUBLISHED
        ]

    async def get_item(self, user_id: int, product_id: int) -> CartItem | None:
        """Найти позицию товара в корзине покупателя."""

        for item in self.items:
            if item.user_id == user_id and item.product_id == product_id:
                return item

        return None

    async def save_item(self, item: CartItem) -> None:
        """Подставить товар к позиции и добавить её, если она новая."""

        item.product = self.products.items[item.product_id]
        if item not in self.items:
            self.items.append(item)

    async def remove(self, item: CartItem) -> None:
        """Убрать позицию из корзины."""

        self.items.remove(item)

    async def clear(self, user_id: int) -> None:
        """Очистить корзину покупателя."""

        self.items = [item for item in self.items if item.user_id != user_id]

    async def remove_items(self, user_id: int) -> None:
        """Очистить корзину после заказа: в памяти это то же, что clear."""

        await self.clear(user_id)


class FakeOrderRepository:
    """Заказы в памяти."""

    def __init__(self) -> None:
        """Начать с пустого списка заказов."""

        self.items: list[Order] = []

    async def add(self, order: Order) -> None:
        """Выдать заказу id и время создания, как это сделала бы БД."""

        order.id = len(self.items) + 1
        order.created_at = datetime.now(UTC)
        order.updated_at = order.created_at
        self.items.append(order)

    async def lock_by_id(self, order_id: int) -> Order | None:
        """Найти заказ по id без блокировки: в памяти гонок нет."""

        for order in self.items:
            if order.id == order_id:
                return order

        return None

    async def save(self, order: Order) -> Order:
        """Вернуть заказ: в памяти он уже сохранён."""

        return order
