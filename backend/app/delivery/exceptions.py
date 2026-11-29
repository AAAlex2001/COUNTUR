"""Ошибки расчёта доставки. В HTTP-коды их переводит app/core/error_handlers.py."""


class DeliveryNotConfiguredError(Exception):
    """Расчёт доставки выключен."""


class InvalidShipmentError(Exception):
    """Посылку нельзя рассчитать."""


class CarrierUnavailableError(Exception):
    """СДЭК временно недоступен."""
