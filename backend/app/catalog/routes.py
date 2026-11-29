"""HTTP-маршруты витрины каталога."""

from typing import Annotated

from fastapi import APIRouter, Depends, Query

from app.catalog.dependencies import (
    get_catalog_filters_usecase,
    get_categories_usecase,
    get_product_reviews_usecase,
    get_product_usecase,
    get_products_sitemap_usecase,
    get_products_usecase,
)
from app.catalog.schemas import (
    CatalogFiltersOut,
    CatalogQueryIn,
    CategoryOut,
    ProductListOut,
    ProductOut,
    ReviewListOut,
    SitemapEntryOut,
)
from app.catalog.usecases.get_catalog_filters import GetCatalogFiltersUseCase
from app.catalog.usecases.get_categories import GetCategoriesUseCase
from app.catalog.usecases.get_product import GetProductUseCase
from app.catalog.usecases.get_product_reviews import GetProductReviewsUseCase
from app.catalog.usecases.get_products import GetProductsUseCase
from app.catalog.usecases.get_products_sitemap import GetProductsSitemapUseCase

router = APIRouter(tags=["catalog"])


@router.get("/categories")
async def get_categories(
    usecase: Annotated[GetCategoriesUseCase, Depends(get_categories_usecase)],
) -> list[CategoryOut]:
    """Категории каталога с количеством товаров в каждой."""

    return await usecase.execute()


@router.get("/catalog/filters")
async def get_catalog_filters(
    usecase: Annotated[GetCatalogFiltersUseCase, Depends(get_catalog_filters_usecase)],
    category: Annotated[str | None, Query(description="Slug категории")] = None,
) -> CatalogFiltersOut:
    """Что показать в панели фильтров: диапазон цен, бренды, характеристики категории."""

    return await usecase.execute(category)


@router.get("/products")
async def get_products(
    query: Annotated[CatalogQueryIn, Query()],
    usecase: Annotated[GetProductsUseCase, Depends(get_products_usecase)],
) -> ProductListOut:
    """Получить товары каталога."""

    return await usecase.execute(query)


@router.get("/products/sitemap")
async def get_products_sitemap(
    usecase: Annotated[GetProductsSitemapUseCase, Depends(get_products_sitemap_usecase)],
) -> list[SitemapEntryOut]:
    """Адреса всех опубликованных товаров для карты сайта."""

    return await usecase.execute()


@router.get("/products/{slug}")
async def get_product(
    slug: str,
    usecase: Annotated[GetProductUseCase, Depends(get_product_usecase)],
) -> ProductOut:
    """Товар целиком: фото, описание, характеристики."""

    return await usecase.execute(slug)


@router.get("/products/{slug}/reviews")
async def get_product_reviews(
    slug: str,
    usecase: Annotated[GetProductReviewsUseCase, Depends(get_product_reviews_usecase)],
    limit: Annotated[int, Query(ge=1, le=50)] = 10,
    offset: Annotated[int, Query(ge=0)] = 0,
) -> ReviewListOut:
    """Опубликованные отзывы товара, свежие первыми."""

    return await usecase.execute(slug, limit, offset)
