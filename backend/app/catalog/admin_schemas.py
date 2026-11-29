"""Схемы запросов и ответов админки каталога."""

from datetime import datetime
from decimal import Decimal

from pydantic import BaseModel, ConfigDict, Field

from app.catalog.models import Availability, Category, Product, PublicationStatus, Review
from app.catalog.schemas import ProductOut, ReviewOut
from app.core.slugs import SLUG_PATTERN


class AdminAttributeOut(BaseModel):
    """Параметр категории для админки."""

    model_config = ConfigDict(from_attributes=True)

    id: int = Field(..., description="ID параметра")
    group: str = Field(..., description="Группа")
    name: str = Field(..., description="Название")
    is_filterable: bool = Field(..., description="Показывать как фильтр в каталоге")
    sort_order: int = Field(..., description="Порядок показа")


class AdminAttributeCreateIn(BaseModel):
    """Новый параметр категории."""

    group: str = Field("Общие", min_length=1, max_length=60, description="Группа")
    name: str = Field(..., min_length=1, max_length=100, description="Название")
    is_filterable: bool = Field(False, description="Показывать как фильтр в каталоге")
    sort_order: int = Field(0, description="Порядок показа")


class AdminAttributeUpdateIn(BaseModel):
    """Изменение параметра. Передаются только поля, которые меняются."""

    group: str | None = Field(None, min_length=1, max_length=60)
    name: str | None = Field(None, min_length=1, max_length=100)
    is_filterable: bool | None = None
    sort_order: int | None = None


class AdminCategoryOut(BaseModel):
    """Категория для админки вместе с её параметрами."""

    model_config = ConfigDict(from_attributes=True)

    id: int = Field(..., description="ID категории")
    slug: str = Field(..., description="Адрес категории")
    name: str = Field(..., description="Название")
    sort_order: int = Field(..., description="Порядок показа")
    attributes: list[AdminAttributeOut] = Field(..., description="Параметры товаров категории")

    @classmethod
    def from_category(cls, category: Category) -> "AdminCategoryOut":
        """Собрать категорию с параметрами."""

        return cls.model_validate(category, from_attributes=True)


class AdminCategoryCreateIn(BaseModel):
    """Новая категория. Без slug он составляется из названия."""

    name: str = Field(..., min_length=2, max_length=100, description="Название")
    slug: str | None = Field(None, max_length=100, pattern=SLUG_PATTERN)
    sort_order: int = Field(0, description="Порядок показа")


class AdminCategoryUpdateIn(BaseModel):
    """Изменение категории. Передаются только поля, которые меняются."""

    name: str | None = Field(None, min_length=2, max_length=100)
    slug: str | None = Field(None, max_length=100, pattern=SLUG_PATTERN)
    sort_order: int | None = None


class AdminBrandCreateIn(BaseModel):
    """Новый бренд. Без slug он составляется из названия."""

    name: str = Field(..., min_length=1, max_length=100, description="Название")
    slug: str | None = Field(None, max_length=100, pattern=SLUG_PATTERN)


class AdminBrandUpdateIn(BaseModel):
    """Изменение бренда. Передаются только поля, которые меняются."""

    name: str | None = Field(None, min_length=1, max_length=100)
    slug: str | None = Field(None, max_length=100, pattern=SLUG_PATTERN)


class AdminSpecIn(BaseModel):
    """Значение характеристики при сохранении товара."""

    model_config = ConfigDict(str_strip_whitespace=True)

    attribute_id: int = Field(..., description="ID параметра категории")
    value: str = Field(..., min_length=1, max_length=255, description="Значение")


class AdminProductCreateIn(BaseModel):
    """Новый товар. Создаётся черновиком: публикация — отдельным изменением статуса."""

    name: str = Field(..., min_length=2, max_length=255, description="Название")
    slug: str | None = Field(None, max_length=255, pattern=SLUG_PATTERN)
    sku: str | None = Field(None, min_length=1, max_length=64, description="Артикул")
    category_id: int = Field(..., description="ID категории")
    brand_name: str | None = Field(
        None, max_length=100, description="Бренд. Если такого нет, он создаётся"
    )
    short_description: str | None = Field(None, max_length=500)
    description: str | None = None
    highlights: list[str] = Field(default_factory=list, max_length=8)
    price: Decimal = Field(..., ge=0, max_digits=10, decimal_places=2, description="Цена")
    old_price: Decimal | None = Field(None, gt=0, max_digits=10, decimal_places=2)
    stock_quantity: int | None = Field(None, ge=0, description="Остаток, если ведётся учёт")
    availability: Availability = Availability.IN_STOCK
    is_hit: bool = False
    sort_order: int = Field(0, description="Порядок в каталоге: меньше — выше")
    specs: list[AdminSpecIn] = Field(default_factory=list, description="Характеристики")


class AdminProductUpdateIn(BaseModel):
    """Изменение товара. Передаются только меняемые поля, specs заменяет весь набор."""

    name: str | None = Field(None, min_length=2, max_length=255)
    slug: str | None = Field(None, max_length=255, pattern=SLUG_PATTERN)
    sku: str | None = Field(None, min_length=1, max_length=64)
    category_id: int | None = None
    brand_name: str | None = Field(None, max_length=100, description="Пусто — без бренда")
    short_description: str | None = Field(None, max_length=500)
    description: str | None = None
    highlights: list[str] | None = Field(None, max_length=8)
    price: Decimal | None = Field(None, ge=0, max_digits=10, decimal_places=2)
    old_price: Decimal | None = Field(None, gt=0, max_digits=10, decimal_places=2)
    stock_quantity: int | None = Field(None, ge=0)
    availability: Availability | None = None
    status: PublicationStatus | None = None
    is_hit: bool | None = None
    sort_order: int | None = None
    specs: list[AdminSpecIn] | None = None


class AdminProductOut(ProductOut):
    """Товар для админки: со служебными полями."""

    category_id: int = Field(..., description="ID категории")
    brand_id: int | None = Field(None, description="ID бренда")
    stock_quantity: int | None = Field(None, description="Остаток на складе")
    status: PublicationStatus = Field(..., description="Публикация")
    sort_order: int = Field(..., description="Порядок в каталоге")
    created_at: datetime = Field(..., description="Когда создан")
    updated_at: datetime = Field(..., description="Когда изменён")

    @classmethod
    def from_product(cls, product: Product) -> "AdminProductOut":
        """Собрать товар для админки."""

        return cls.model_validate(product, from_attributes=True)


class AdminProductListOut(BaseModel):
    """Страница списка товаров в админке."""

    products: list[AdminProductOut]
    total: int = Field(..., description="Сколько товаров подходит под фильтры")

    @classmethod
    def from_products(cls, products: list[Product], total: int) -> "AdminProductListOut":
        """Собрать страницу товаров для админки."""

        return cls(
            products=[AdminProductOut.from_product(product) for product in products],
            total=total,
        )


class AdminImageOrderIn(BaseModel):
    """Новый порядок фото товара. Первое в списке становится главным."""

    image_ids: list[int] = Field(..., min_length=1, description="ID всех фото товара по порядку")


class AdminReviewOut(ReviewOut):
    """Отзыв для админки."""

    product_id: int = Field(..., description="ID товара")
    is_published: bool = Field(..., description="Виден ли на сайте")

    @classmethod
    def from_review(cls, review: Review) -> "AdminReviewOut":
        """Собрать отзыв для админки."""

        return cls.model_validate(review, from_attributes=True)


class AdminReviewListOut(BaseModel):
    """Страница отзывов товара в админке."""

    reviews: list[AdminReviewOut]
    total: int = Field(..., description="Сколько всего отзывов у товара")

    @classmethod
    def from_reviews(cls, reviews: list[Review], total: int) -> "AdminReviewListOut":
        """Собрать страницу отзывов для админки."""

        return cls(
            reviews=[AdminReviewOut.from_review(review) for review in reviews],
            total=total,
        )


class AdminReviewUpdateIn(BaseModel):
    """Изменение отзыва. Передаются только поля, которые меняются."""

    author_name: str | None = Field(None, min_length=1, max_length=100)
    rating: int | None = Field(None, ge=1, le=5)
    text: str | None = Field(None, min_length=1, max_length=5000)
    is_published: bool | None = None


class AdminCatalogQueryIn(BaseModel):
    """Отбор товаров в админке."""

    q: str | None = Field(None, max_length=100, description="Поиск по названию и артикулу")
    category_id: int | None = Field(None, description="ID категории")
    status: PublicationStatus | None = Field(
        None, description="Публикация: draft, published или unpublished"
    )
    limit: int = Field(50, ge=1, le=200)
    offset: int = Field(0, ge=0)
