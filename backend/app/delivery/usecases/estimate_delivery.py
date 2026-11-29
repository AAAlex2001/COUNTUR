"""Расчёт стоимости и сроков доставки посылки."""

from app.delivery.client import CdekClient
from app.delivery.exceptions import DeliveryNotConfiguredError
from app.delivery.schemas import DeliveryEstimateIn, DeliveryTariffOut


class EstimateDeliveryUseCase:
    """Рассчитать доставку посылки."""

    def __init__(self, carrier: CdekClient, origin_code: int, enabled: bool) -> None:
        """Запомнить клиента СДЭК и город отправителя."""

        self.carrier = carrier
        self.origin_code = origin_code
        self.enabled = enabled

    async def execute(self, shipment: DeliveryEstimateIn) -> list[DeliveryTariffOut]:
        """Найти город получателя и вернуть тарифы от дешёвого к дорогому."""

        if not self.enabled:
            raise DeliveryNotConfiguredError("Расчёт доставки пока недоступен.")

        destination_code = await self.carrier.find_city_code(shipment.city, shipment.postal_code)
        tariffs = await self.carrier.get_tariffs(
            origin_code=self.origin_code,
            destination_code=destination_code,
            shipment=shipment,
        )
        tariffs = sorted(tariffs, key=lambda tariff: tariff.delivery_sum)

        return [DeliveryTariffOut.from_tariff(tariff) for tariff in tariffs]
