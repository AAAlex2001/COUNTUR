"""Схемы подборок для сайта."""

from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

from app.catalog.schemas import ProductCardOut
from app.collections.models import Collection

Placement = Literal["home", "catalog"]


class CollectionOut(BaseModel):
    """Подборка для сайта: только опубликованные товары."""

    model_config = ConfigDict(from_attributes=True)

    id: int = Field(..., description="ID подборки")
    slug: str = Field(..., description="Адрес подборки")
    title: str = Field(..., description="Название")
    description: str | None = Field(None, description="Описание")
    products: list[ProductCardOut] = Field(
        ..., validation_alias="published_products", description="Товары подборки"
    )

    @classmethod
    def from_collection(cls, collection: Collection) -> "CollectionOut":
        """Собрать подборку для сайта."""

        return cls.model_validate(collection, from_attributes=True)
