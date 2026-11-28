"""Сценарий добавления товара в корзину."""

from app.cart.models import Cart, CartItem
from app.cart.repo import CartRepository
from app.cart.schemas import CartSchema
from app.cart.validators import validate_purchase
from app.catalog.exceptions import ProductNotFoundError
from app.catalog.products_repo import ProductRepository


class AddCartItemUseCase:
    """Положить товар в корзину. Если он там уже есть, количество складывается."""

    def __init__(self, cart: CartRepository, products: ProductRepository) -> None:
        """Подключить корзину и каталог товаров."""

        self.cart = cart
        self.products = products

    async def execute(self, user_id: int, product_id: int, quantity: int) -> CartSchema:
        """Добавить выбранное количество товара."""

        await self.cart.lock_cart(user_id)
        product = await self.products.lock_published_by_id(product_id)
        if product is None:
            raise ProductNotFoundError(product_id)

        item = await self.cart.get_item(user_id, product_id)
        if item is None:
            item = CartItem(user_id=user_id, product_id=product_id, quantity=0)

        new_quantity = item.quantity + quantity
        validate_purchase(product, new_quantity)

        item.quantity = new_quantity
        await self.cart.save_item(item)
        items = await self.cart.list_items(user_id)

        return CartSchema.model_validate(Cart(items))
