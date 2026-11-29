"""Входные и выходные схемы расчёта доставки."""

from pydantic import BaseModel, ConfigDict, Field

from app.core.config import Settings
from app.delivery.responses import CdekTariff


class DeliveryEstimateIn(BaseModel):
    """Город и почтовый индекс получения, вес в граммах и размеры посылки в сантиметрах."""

    model_config = ConfigDict(str_strip_whitespace=True)

    city: str = Field(min_length=2, max_length=120, description="Название города")
    postal_code: str = Field(
        "",
        pattern=r"^(\d{6})?$",
        description="Почтовый индекс: нужен, если городов с таким названием несколько",
    )
    weight: int = Field(gt=0, le=1_000_000)
    length: int = Field(gt=0, le=500)
    width: int = Field(gt=0, le=500)
    height: int = Field(gt=0, le=500)


class DeliveryTariffOut(BaseModel):
    """Стоимость тарифа в рублях и диапазон сроков доставки в днях."""

    tariff_code: int
    tariff_name: str
    delivery_sum: float
    period_min: int
    period_max: int

    @classmethod
    def from_tariff(cls, tariff: CdekTariff) -> "DeliveryTariffOut":
        """Собрать тариф из ответа СДЭК."""

        return cls.model_validate(tariff, from_attributes=True)


class DeliveryAvailabilityOut(BaseModel):
    """Готовность настроек для расчёта доставки."""

    available: bool

    @classmethod
    def from_settings(cls, settings: Settings) -> "DeliveryAvailabilityOut":
        """Собрать признак доступности из настроек."""

        return cls(available=settings.delivery_enabled)
