from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field

from app.catalog.models import Availability


class BrandSchema(BaseModel):
    """Производитель."""

    model_config = ConfigDict(from_attributes=True)

    id: int = Field(..., description="ID бренда")
    slug: str = Field(..., description="Адрес бренда в фильтре")
    name: str = Field(..., description="Название")


class CategoryShortSchema(BaseModel):
    """Категория внутри карточки товара."""

    model_config = ConfigDict(from_attributes=True)

    id: int = Field(..., description="ID категории")
    slug: str = Field(..., description="Адрес категории в фильтре")
    name: str = Field(..., description="Название")


class ImageSchema(BaseModel):
    """Фото товара."""

    model_config = ConfigDict(from_attributes=True)

    id: int = Field(..., description="ID фото")
    url: str = Field(..., description="Адрес файла")
    sort_order: int = Field(..., description="Порядок показа, первое фото — главное")


class SpecSchema(BaseModel):
    """Характеристика товара."""

    model_config = ConfigDict(from_attributes=True)

    attribute_id: int = Field(..., description="ID параметра категории")
    group: str = Field(..., description="Группа, например «Частоты»")
    name: str = Field(..., description="Название параметра")
    value: str = Field(..., description="Значение")


class ProductCardSchema(BaseModel):
    """Товар в списке: каталог, подборки, избранное."""

    model_config = ConfigDict(from_attributes=True)

    id: int = Field(..., description="ID товара")
    slug: str = Field(..., description="Адрес страницы товара")
    name: str = Field(..., description="Название")
    category: CategoryShortSchema
    brand: BrandSchema | None = Field(None, description="Производитель")
    highlights: list[str] = Field(..., description="Ключевые характеристики для карточки")
    price: Decimal = Field(..., description="Цена в рублях")
    old_price: Decimal | None = Field(None, description="Цена до скидки")
    discount_percent: int | None = Field(None, description="Скидка в процентах")
    availability: Availability = Field(..., description="Наличие")
    is_hit: bool = Field(..., description="Показывать метку «Хит»")
    image_url: str | None = Field(None, description="Главное фото")
    rating: Decimal | None = Field(None, description="Средняя оценка по отзывам")
    reviews_count: int = Field(..., description="Количество отзывов")


class ProductSchema(ProductCardSchema):
    """Товар целиком для страницы товара."""

    sku: str | None = Field(None, description="Артикул")
    short_description: str | None = Field(None, description="Краткое описание")
    description: str | None = Field(None, description="Полное описание")
    images: list[ImageSchema] = Field(..., description="Все фото по порядку")
    specs: list[SpecSchema] = Field(
        ..., validation_alias="sorted_specs", description="Характеристики"
    )


class ReviewSchema(BaseModel):
    """Отзыв на странице товара."""

    model_config = ConfigDict(from_attributes=True)

    id: int = Field(..., description="ID отзыва")
    author_name: str = Field(..., description="Имя автора")
    rating: int = Field(..., description="Оценка от 1 до 5")
    text: str = Field(..., description="Текст отзыва")
    created_at: datetime = Field(..., description="Когда оставлен")


class ProductListSchema(BaseModel):
    """Страница каталога."""

    products: list[ProductCardSchema]
    total: int = Field(..., description="Сколько товаров подходит под фильтры")


class ReviewListSchema(BaseModel):
    """Отзывы товара с общим количеством."""

    reviews: list[ReviewSchema]
    total: int = Field(..., description="Сколько отзывов опубликовано")
