"""Схемы подборок для админки."""

from pydantic import BaseModel, ConfigDict, Field

from app.catalog.schemas import ProductCardOut
from app.collections.models import Collection
from app.core.slugs import SLUG_PATTERN


class AdminCollectionOut(BaseModel):
    """Подборка для админки: со всеми товарами и настройками показа."""

    model_config = ConfigDict(from_attributes=True)

    id: int = Field(..., description="ID подборки")
    slug: str = Field(..., description="Адрес подборки")
    title: str = Field(..., description="Название")
    description: str | None = Field(None, description="Описание")
    show_on_home: bool = Field(..., description="Показывать на главной")
    show_in_catalog: bool = Field(..., description="Показывать в каталоге")
    is_active: bool = Field(..., description="Включена ли подборка")
    sort_order: int = Field(..., description="Порядок показа")
    product_ids: list[int] = Field(..., description="ID товаров подборки")
    products: list[ProductCardOut] = Field(..., description="Товары подборки")

    @classmethod
    def from_collection(cls, collection: Collection) -> "AdminCollectionOut":
        """Собрать подборку для админки."""

        return cls.model_validate(collection, from_attributes=True)


class AdminCollectionCreateIn(BaseModel):
    """Новая подборка. Без slug он составляется из названия."""

    title: str = Field(..., min_length=2, max_length=150, description="Название")
    slug: str | None = Field(None, max_length=150, pattern=SLUG_PATTERN)
    description: str | None = Field(None, max_length=300, description="Описание")
    show_on_home: bool = Field(True, description="Показывать на главной")
    show_in_catalog: bool = Field(False, description="Показывать в каталоге")
    is_active: bool = Field(True, description="Включена ли подборка")
    sort_order: int = Field(0, description="Порядок показа")
    product_ids: list[int] = Field(default_factory=list, description="ID товаров подборки")


class AdminCollectionUpdateIn(BaseModel):
    """Изменение подборки. Передаются только меняемые поля, product_ids заменяет состав."""

    title: str | None = Field(None, min_length=2, max_length=150)
    slug: str | None = Field(None, max_length=150, pattern=SLUG_PATTERN)
    description: str | None = Field(None, max_length=300)
    show_on_home: bool | None = None
    show_in_catalog: bool | None = None
    is_active: bool | None = None
    sort_order: int | None = None
    product_ids: list[int] | None = None
