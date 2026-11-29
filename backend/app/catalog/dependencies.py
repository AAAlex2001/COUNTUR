"""Сборка сценариев витрины каталога."""

from app.catalog.categories_repo import CategoryRepository
from app.catalog.filters_repo import CatalogFilterRepository
from app.catalog.products_repo import ProductRepository
from app.catalog.reviews_repo import ReviewRepository
from app.catalog.usecases.get_catalog_filters import GetCatalogFiltersUseCase
from app.catalog.usecases.get_categories import GetCategoriesUseCase
from app.catalog.usecases.get_product import GetProductUseCase
from app.catalog.usecases.get_product_reviews import GetProductReviewsUseCase
from app.catalog.usecases.get_products import GetProductsUseCase
from app.catalog.usecases.get_products_sitemap import GetProductsSitemapUseCase
from app.core.database import DatabaseSession


def get_categories_usecase(db: DatabaseSession) -> GetCategoriesUseCase:
    """Категории каталога с количеством товаров в каждой."""

    return GetCategoriesUseCase(categories=CategoryRepository(db))


def get_catalog_filters_usecase(db: DatabaseSession) -> GetCatalogFiltersUseCase:
    """Фильтры каталога."""

    return GetCatalogFiltersUseCase(
        categories=CategoryRepository(db),
        options=CatalogFilterRepository(db),
    )


def get_products_usecase(db: DatabaseSession) -> GetProductsUseCase:
    """Список опубликованных товаров с поиском, фильтрами и сортировкой."""

    return GetProductsUseCase(products=ProductRepository(db))


def get_products_sitemap_usecase(db: DatabaseSession) -> GetProductsSitemapUseCase:
    """Адреса всех опубликованных товаров для карты сайта."""

    return GetProductsSitemapUseCase(products=ProductRepository(db))


def get_product_usecase(db: DatabaseSession) -> GetProductUseCase:
    """Товар целиком: фото, описание, характеристики."""

    return GetProductUseCase(products=ProductRepository(db))


def get_product_reviews_usecase(db: DatabaseSession) -> GetProductReviewsUseCase:
    """Опубликованные отзывы товара, свежие первыми."""

    return GetProductReviewsUseCase(
        products=ProductRepository(db),
        reviews=ReviewRepository(db),
    )
