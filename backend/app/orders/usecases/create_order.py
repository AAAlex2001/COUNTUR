"""Оформление заказа из корзины покупателя."""

from decimal import Decimal

from app.cart.exceptions import ProductUnavailableError
from app.cart.models import CartItem
from app.cart.repo import CartRepository
from app.cart.validators import validate_purchase
from app.catalog.models import Product, PublicationStatus
from app.catalog.products_repo import ProductRepository
from app.orders.exceptions import EmptyCartError
from app.orders.mail_queue_repo import OrderMailQueue
from app.orders.models import Order, OrderItem, OrderMailKind, OrderStatus, PaymentStatus
from app.orders.orders_repo import OrderRepository
from app.orders.schemas import OrderCreateIn, OrderOut
from app.orders.stock import write_off_stock
from app.orders.validators import normalize_phone
from app.users.models import User


def prepare_order_item(item: CartItem, product: Product | None) -> OrderItem:
    """Проверить товар позиции и зафиксировать её название, артикул и цену."""

    if product is None or product.status != PublicationStatus.PUBLISHED:
        raise ProductUnavailableError("Один из товаров корзины больше не продаётся")

    validate_purchase(product, item.quantity)

    return OrderItem(
        product_id=product.id,
        product_name=product.name,
        product_sku=product.sku,
        price=product.price,
        quantity=item.quantity,
    )


def build_order(buyer: User, phone: str, payload: OrderCreateIn, items: list[OrderItem]) -> Order:
    """Собрать новый заказ из контактов покупателя и подготовленных позиций."""

    return Order(
        buyer=buyer,
        customer_name=payload.customer_name,
        customer_phone=phone,
        customer_email=payload.customer_email,
        delivery_method=payload.delivery_method,
        payment_method=payload.payment_method,
        delivery_address=payload.delivery_address,
        comment=payload.comment,
        status=OrderStatus.NEW,
        payment_status=PaymentStatus.UNPAID,
        total=sum((item.subtotal for item in items), Decimal(0)),
        items=items,
    )


class CreateOrderUseCase:
    """Оформить заказ из корзины покупателя."""

    def __init__(
        self,
        orders: OrderRepository,
        cart: CartRepository,
        products: ProductRepository,
        mail: OrderMailQueue,
    ) -> None:
        """Подключить заказы, корзину, товары и очередь писем."""

        self.orders = orders
        self.cart = cart
        self.products = products
        self.mail = mail

    async def execute(self, user_id: int, payload: OrderCreateIn) -> OrderOut:
        """Оформить заказ: списать остатки, сохранить заказ, очистить корзину, поставить письмо."""

        phone = normalize_phone(payload.customer_phone)

        buyer = await self.cart.lock_cart(user_id)
        cart_items = await self.cart.list_items(user_id)
        if not cart_items:
            raise EmptyCartError("Корзина пуста")

        products = await self.products.lock_for_stock([item.product_id for item in cart_items])
        items = [prepare_order_item(item, products.get(item.product_id)) for item in cart_items]
        for item in cart_items:
            write_off_stock(products[item.product_id], item.quantity)

        order = build_order(buyer, phone, payload, items)
        await self.orders.add(order)
        await self.cart.remove_items(user_id)

        if buyer.notify_orders:
            await self.mail.enqueue(order, kind=OrderMailKind.CONFIRMATION)

        order = await self.orders.save(order)

        return OrderOut.from_order(order)
