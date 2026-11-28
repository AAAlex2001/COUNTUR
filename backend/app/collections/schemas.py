from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

from app.catalog.product_details import ProductCardSchema

Placement = Literal["home", "catalog"]


class CollectionSchema(BaseModel):
    """Подборка для сайта: только опубликованные товары."""

    model_config = ConfigDict(from_attributes=True)

    id: int = Field(..., description="ID подборки")
    slug: str = Field(..., description="Адрес подборки")
    title: str = Field(..., description="Название")
    description: str | None = Field(None, description="Описание")
    products: list[ProductCardSchema] = Field(
        ..., validation_alias="published_products", description="Товары подборки"
    )
