"""Схемы запросов и ответов витрины каталога."""

from datetime import datetime
from decimal import Decimal
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

from app.catalog.models import Attribute, Availability, Brand, Category, Product, Review

ProductSort = Literal["popular", "price_asc", "price_desc", "name_asc", "name_desc"]


class CatalogQueryIn(BaseModel):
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


class BrandOut(BaseModel):
    """Производитель."""

    model_config = ConfigDict(from_attributes=True)

    id: int = Field(..., description="ID бренда")
    slug: str = Field(..., description="Адрес бренда в фильтре")
    name: str = Field(..., description="Название")

    @classmethod
    def from_brand(cls, brand: Brand) -> "BrandOut":
        """Собрать бренд."""

        return cls.model_validate(brand, from_attributes=True)


class CategoryShortOut(BaseModel):
    """Категория внутри карточки товара."""

    model_config = ConfigDict(from_attributes=True)

    id: int = Field(..., description="ID категории")
    slug: str = Field(..., description="Адрес категории в фильтре")
    name: str = Field(..., description="Название")


class CategoryOut(CategoryShortOut):
    """Категория для бокового фильтра каталога."""

    products_count: int = Field(..., description="Сколько опубликованных товаров в категории")

    @classmethod
    def from_category(cls, category: Category, products_count: int) -> "CategoryOut":
        """Собрать категорию с числом её товаров."""

        return cls(
            id=category.id,
            slug=category.slug,
            name=category.name,
            products_count=products_count,
        )


class ImageOut(BaseModel):
    """Фото товара."""

    model_config = ConfigDict(from_attributes=True)

    id: int = Field(..., description="ID фото")
    url: str = Field(..., description="Адрес файла")
    sort_order: int = Field(..., description="Порядок показа, первое фото — главное")


class SpecOut(BaseModel):
    """Характеристика товара."""

    model_config = ConfigDict(from_attributes=True)

    attribute_id: int = Field(..., description="ID параметра категории")
    group: str = Field(..., description="Группа, например «Частоты»")
    name: str = Field(..., description="Название параметра")
    value: str = Field(..., description="Значение")


class ProductCardOut(BaseModel):
    """Товар в списке: каталог, подборки, избранное."""

    model_config = ConfigDict(from_attributes=True)

    id: int = Field(..., description="ID товара")
    slug: str = Field(..., description="Адрес страницы товара")
    name: str = Field(..., description="Название")
    category: CategoryShortOut
    brand: BrandOut | None = Field(None, description="Производитель")
    highlights: list[str] = Field(..., description="Ключевые характеристики для карточки")
    price: Decimal = Field(..., description="Цена в рублях")
    old_price: Decimal | None = Field(None, description="Цена до скидки")
    discount_percent: int | None = Field(None, description="Скидка в процентах")
    availability: Availability = Field(..., description="Наличие")
    is_hit: bool = Field(..., description="Показывать метку «Хит»")
    image_url: str | None = Field(None, description="Главное фото")
    rating: Decimal | None = Field(None, description="Средняя оценка по отзывам")
    reviews_count: int = Field(..., description="Количество отзывов")

    @classmethod
    def from_product(cls, product: Product) -> "ProductCardOut":
        """Собрать карточку товара."""

        return cls.model_validate(product, from_attributes=True)


class ProductOut(ProductCardOut):
    """Товар целиком для страницы товара."""

    sku: str | None = Field(None, description="Артикул")
    short_description: str | None = Field(None, description="Краткое описание")
    description: str | None = Field(None, description="Полное описание")
    images: list[ImageOut] = Field(..., description="Все фото по порядку")
    specs: list[SpecOut] = Field(
        ..., validation_alias="sorted_specs", description="Характеристики"
    )

    @classmethod
    def from_product(cls, product: Product) -> "ProductOut":
        """Собрать страницу товара."""

        return cls.model_validate(product, from_attributes=True)


class ProductListOut(BaseModel):
    """Страница каталога."""

    products: list[ProductCardOut]
    total: int = Field(..., description="Сколько товаров подходит под фильтры")

    @classmethod
    def from_products(cls, products: list[Product], total: int) -> "ProductListOut":
        """Собрать страницу товаров."""

        return cls(
            products=[ProductCardOut.from_product(product) for product in products],
            total=total,
        )


class ReviewOut(BaseModel):
    """Отзыв на странице товара."""

    model_config = ConfigDict(from_attributes=True)

    id: int = Field(..., description="ID отзыва")
    author_name: str = Field(..., description="Имя автора")
    rating: int = Field(..., description="Оценка от 1 до 5")
    text: str = Field(..., description="Текст отзыва")
    created_at: datetime = Field(..., description="Когда оставлен")

    @classmethod
    def from_review(cls, review: Review) -> "ReviewOut":
        """Собрать отзыв."""

        return cls.model_validate(review, from_attributes=True)


class ReviewListOut(BaseModel):
    """Отзывы товара с общим количеством."""

    reviews: list[ReviewOut]
    total: int = Field(..., description="Сколько отзывов опубликовано")

    @classmethod
    def from_reviews(cls, reviews: list[Review], total: int) -> "ReviewListOut":
        """Собрать страницу отзывов."""

        return cls(reviews=[ReviewOut.from_review(review) for review in reviews], total=total)


class SitemapEntryOut(BaseModel):
    """Запись карты сайта: адрес товара и дата последнего изменения."""

    slug: str = Field(..., description="Адрес страницы товара")
    updated_at: datetime = Field(..., description="Когда изменён")

    @classmethod
    def from_entry(cls, slug: str, updated_at: datetime) -> "SitemapEntryOut":
        """Собрать запись карты сайта."""

        return cls(slug=slug, updated_at=updated_at)


class AttributeFilterOut(BaseModel):
    """Фильтр по одной характеристике со всеми значениями, которые есть в каталоге."""

    id: int = Field(..., description="ID параметра, подставляется в spec=ID:значение")
    group: str = Field(..., description="Группа параметра")
    name: str = Field(..., description="Название параметра")
    values: list[str] = Field(..., description="Доступные значения")

    @classmethod
    def from_attribute(cls, attribute: Attribute, values: list[str]) -> "AttributeFilterOut":
        """Собрать фильтр по параметру и его значениям."""

        return cls(id=attribute.id, group=attribute.group, name=attribute.name, values=values)


class CatalogFiltersOut(BaseModel):
    """Что показать в боковой панели фильтров."""

    price_min: Decimal | None = Field(None, description="Самая низкая цена")
    price_max: Decimal | None = Field(None, description="Самая высокая цена")
    brands: list[BrandOut] = Field(..., description="Бренды, у которых есть товары")
    attributes: list[AttributeFilterOut] = Field(
        ..., description="Фильтры по характеристикам. Пусто, пока не выбрана категория"
    )

    @classmethod
    def from_options(
        cls,
        price_min: Decimal | None,
        price_max: Decimal | None,
        brands: list[Brand],
        attributes: list[Attribute],
        values: dict[int, list[str]],
    ) -> "CatalogFiltersOut":
        """Собрать панель фильтров из найденных вариантов."""

        return cls(
            price_min=price_min,
            price_max=price_max,
            brands=[BrandOut.from_brand(brand) for brand in brands],
            attributes=[
                AttributeFilterOut.from_attribute(attribute, values[attribute.id])
                for attribute in attributes
            ],
        )
