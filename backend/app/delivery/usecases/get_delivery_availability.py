from app.core.config import Settings
from app.delivery.schemas import DeliveryAvailability


class GetDeliveryAvailabilityUseCase:
    """Проверить доступность доставки."""

    def __init__(self, settings: Settings) -> None:
        """Подключить настройки доставки."""

        self.settings = settings

    def execute(self) -> DeliveryAvailability:
        """Проверить доступность доставки."""

        return DeliveryAvailability(available=self.settings.delivery_enabled)
