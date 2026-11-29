"""Правила изменения остатка товара. Товар заранее блокирует ProductRepository.lock_for_stock.

Остаток None означает, что количество не учитывается: его не списывают и не возвращают.
"""

from app.catalog.models import Availability, Product


def write_off_stock(product: Product, quantity: int) -> None:
    """Списать проданное количество и обновить наличие."""

    if product.stock_quantity is None:
        return

    product.stock_quantity -= quantity

    if product.stock_quantity == 0:
        product.availability = Availability.OUT_OF_STOCK


def restore_stock(product: Product, quantity: int) -> None:
    """Вернуть товар на склад после отмены заказа."""

    if product.stock_quantity is None:
        return

    product.stock_quantity += quantity

    if product.availability == Availability.OUT_OF_STOCK:
        product.availability = Availability.IN_STOCK
