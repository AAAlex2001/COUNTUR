"""Ответы API о блоках главной страницы."""

from pydantic import BaseModel, Field

from app.landing.models import Hero, HeroContent, Promotion


class HeroOut(BaseModel):
    """Первый экран."""

    image_url: str | None = Field(None, description="Адрес картинки. Пусто, пока её не загрузили")

    @classmethod
    def from_hero(cls, hero: Hero) -> "HeroOut":
        """Собрать первый экран."""

        return cls.model_validate(hero, from_attributes=True)


class HeroStatisticOut(BaseModel):
    """Показатель первого экрана."""

    value: str
    label: str


class HeroContentOut(BaseModel):
    """Тексты и показ первого экрана."""

    is_visible: bool
    overline: str
    title: str
    description: str
    catalog_button_label: str
    support_button_label: str
    image_alt: str
    image_badge: str
    statistics: list[HeroStatisticOut]

    @classmethod
    def from_content(cls, content: HeroContent) -> "HeroContentOut":
        """Собрать тексты первого экрана."""

        return cls.model_validate(content, from_attributes=True)


class PromotionOut(BaseModel):
    """Рекламный блок главной страницы. Пустые значения — пока блок не настроен."""

    label: str = ""
    title: str = ""
    text: str = ""
    button_label: str = ""
    button_url: str = ""
    is_visible: bool = False
    image_url: str | None = Field(None, description="Адрес картинки. Пусто, пока её не загрузили")

    @classmethod
    def from_promotion(cls, promotion: Promotion) -> "PromotionOut":
        """Собрать рекламный блок."""

        return cls.model_validate(promotion, from_attributes=True)
