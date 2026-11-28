from datetime import datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

from app.catalog.product_details import (
    BrandSchema,
    CategoryShortSchema,
)

ProductSort = Literal["popular", "price_asc", "price_desc", "name_asc", "name_desc"]


class CategorySchema(CategoryShortSchema):
    """Категория для бокового фильтра каталога."""

    products_count: int = Field(..., description="Сколько опубликованных товаров в категории")


class SitemapEntrySchema(BaseModel):
    """Запись карты сайта: адрес товара и дата последнего изменения."""

    model_config = ConfigDict(from_attributes=True)

    slug: str = Field(..., description="Адрес страницы товара")
    updated_at: datetime = Field(..., description="Когда изменён")


class AttributeFilterSchema(BaseModel):
    """Фильтр по одной характеристике со всеми значениями, которые есть в каталоге."""

    model_config = ConfigDict(from_attributes=True)

    id: int = Field(..., description="ID параметра, подставляется в spec=ID:значение")
    group: str = Field(..., description="Группа параметра")
    name: str = Field(..., description="Название параметра")
    values: list[str] = Field(..., description="Доступные значения")


class CatalogFiltersSchema(BaseModel):
    """Что показать в боковой панели фильтров."""

    model_config = ConfigDict(from_attributes=True)

    price_min: Decimal | None = Field(None, description="Самая низкая цена")
    price_max: Decimal | None = Field(None, description="Самая высокая цена")
    brands: list[BrandSchema] = Field(..., description="Бренды, у которых есть товары")
    attributes: list[AttributeFilterSchema] = Field(
        ..., description="Фильтры по характеристикам. Пусто, пока не выбрана категория"
    )


class CatalogQuery(BaseModel):
    """Отбор и сортировка товаров."""

    q: str | None = Field(None, max_length=100, description="Поиск по названию")
    category: list[str] = Field(default_factory=list, description="Slug категорий")
    brand: list[str] = Field(default_factory=list, description="Slug брендов")
    in_stock: bool = Field(False, description="Только товары в наличии")
    featured: bool = Field(False, description="Только хиты и товары со скидкой")
    price_min: Decimal | None = Field(None, ge=0, description="Цена от")
    price_max: Decimal | None = Field(None, ge=0, description="Цена до")
    spec: list[str] = Field(
        default_factory=list, description="Фильтр по характеристике: ID параметра:значение"
    )
    sort: ProductSort = Field("popular", description="Сортировка")
    limit: int = Field(24, ge=1, le=100)
    offset: int = Field(0, ge=0)
