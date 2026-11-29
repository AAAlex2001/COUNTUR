"""Проверка, включён ли расчёт доставки."""

from app.core.config import Settings
from app.delivery.schemas import DeliveryAvailabilityOut


class GetDeliveryAvailabilityUseCase:
    """Проверить доступность доставки."""

    def __init__(self, settings: Settings) -> None:
        """Подключить настройки доставки."""

        self.settings = settings

    def execute(self) -> DeliveryAvailabilityOut:
        """Проверить доступность доставки."""

        return DeliveryAvailabilityOut.from_settings(self.settings)
