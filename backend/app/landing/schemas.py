from pydantic import BaseModel, ConfigDict, Field

from app.landing.content import HeroContentFields, PromotionFields


class HeroSchema(BaseModel):
    """Первый экран."""

    model_config = ConfigDict(from_attributes=True)

    image_url: str | None = Field(None, description="Адрес картинки. Пусто, пока её не загрузили")


class HeroContentSchema(HeroContentFields):
    """Настройки первого экрана."""

    model_config = ConfigDict(from_attributes=True)


class PromotionSchema(PromotionFields):
    """Рекламный блок главной страницы."""

    model_config = ConfigDict(from_attributes=True)

    image_url: str | None = Field(None, description="Адрес картинки. Пусто, пока её не загрузили")
