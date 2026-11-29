"""Ошибки бизнес-логики заказов. В HTTP-коды их переводит app/core/error_handlers.py."""


class EmptyCartError(ValueError):
    """Заказ нельзя оформить: корзина пуста."""


class OrderNotFoundError(LookupError):
    """Заказ не найден."""


class InvalidPhoneError(ValueError):
    """Телефон покупателя не похож на номер."""


class OrderStatusError(ValueError):
    """Заказ нельзя перевести в запрошенный статус."""
