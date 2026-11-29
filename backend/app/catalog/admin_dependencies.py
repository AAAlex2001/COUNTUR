"""Сборка сценариев админки каталога."""

from app.catalog.admin_brands_repo import AdminBrandRepository
from app.catalog.admin_categories_repo import AdminCategoryRepository
from app.catalog.admin_products_repo import AdminProductRepository
from app.catalog.admin_reviews_repo import AdminReviewRepository
from app.catalog.usecases.admin.add_product_image import AddProductImageUseCase
from app.catalog.usecases.admin.create_attribute import CreateAttributeUseCase
from app.catalog.usecases.admin.create_brand import CreateBrandUseCase
from app.catalog.usecases.admin.create_category import CreateCategoryUseCase
from app.catalog.usecases.admin.create_product import CreateProductUseCase
from app.catalog.usecases.admin.delete_attribute import DeleteAttributeUseCase
from app.catalog.usecases.admin.delete_brand import DeleteBrandUseCase
from app.catalog.usecases.admin.delete_category import DeleteCategoryUseCase
from app.catalog.usecases.admin.delete_product import DeleteProductUseCase
from app.catalog.usecases.admin.delete_review import DeleteReviewUseCase
from app.catalog.usecases.admin.get_product import GetProductUseCase
from app.catalog.usecases.admin.list_brands import ListBrandsUseCase
from app.catalog.usecases.admin.list_categories import ListCategoriesUseCase
from app.catalog.usecases.admin.list_product_reviews import ListProductReviewsUseCase
from app.catalog.usecases.admin.list_products import ListProductsUseCase
from app.catalog.usecases.admin.remove_product_image import RemoveProductImageUseCase
from app.catalog.usecases.admin.reorder_product_images import ReorderProductImagesUseCase
from app.catalog.usecases.admin.update_attribute import UpdateAttributeUseCase
from app.catalog.usecases.admin.update_brand import UpdateBrandUseCase
from app.catalog.usecases.admin.update_category import UpdateCategoryUseCase
from app.catalog.usecases.admin.update_product import UpdateProductUseCase
from app.catalog.usecases.admin.update_review import UpdateReviewUseCase
from app.core.database import DatabaseSession


def get_list_categories_usecase(db: DatabaseSession) -> ListCategoriesUseCase:
    """Все категории вместе с параметрами."""

    return ListCategoriesUseCase(categories=AdminCategoryRepository(db))


def get_create_category_usecase(db: DatabaseSession) -> CreateCategoryUseCase:
    """Создать категорию."""

    return CreateCategoryUseCase(categories=AdminCategoryRepository(db))


def get_update_category_usecase(db: DatabaseSession) -> UpdateCategoryUseCase:
    """Изменить название, адрес или порядок категории."""

    return UpdateCategoryUseCase(categories=AdminCategoryRepository(db))


def get_delete_category_usecase(db: DatabaseSession) -> DeleteCategoryUseCase:
    """Удалить пустую категорию."""

    return DeleteCategoryUseCase(categories=AdminCategoryRepository(db))


def get_create_attribute_usecase(db: DatabaseSession) -> CreateAttributeUseCase:
    """Добавить параметр в набор характеристик категории."""

    return CreateAttributeUseCase(categories=AdminCategoryRepository(db))


def get_update_attribute_usecase(db: DatabaseSession) -> UpdateAttributeUseCase:
    """Изменить параметр категории."""

    return UpdateAttributeUseCase(categories=AdminCategoryRepository(db))


def get_delete_attribute_usecase(db: DatabaseSession) -> DeleteAttributeUseCase:
    """Удаление параметра."""

    return DeleteAttributeUseCase(categories=AdminCategoryRepository(db))


def get_list_brands_usecase(db: DatabaseSession) -> ListBrandsUseCase:
    """Все бренды."""

    return ListBrandsUseCase(brands=AdminBrandRepository(db))


def get_create_brand_usecase(db: DatabaseSession) -> CreateBrandUseCase:
    """Создать бренд."""

    return CreateBrandUseCase(brands=AdminBrandRepository(db))


def get_update_brand_usecase(db: DatabaseSession) -> UpdateBrandUseCase:
    """Изменить название или адрес бренда."""

    return UpdateBrandUseCase(brands=AdminBrandRepository(db))


def get_delete_brand_usecase(db: DatabaseSession) -> DeleteBrandUseCase:
    """Удаление бренда."""

    return DeleteBrandUseCase(brands=AdminBrandRepository(db))


def get_list_products_usecase(db: DatabaseSession) -> ListProductsUseCase:
    """Все товары, включая черновики, в порядке показа в каталоге."""

    return ListProductsUseCase(products=AdminProductRepository(db))


def get_create_product_usecase(db: DatabaseSession) -> CreateProductUseCase:
    """Создать товар черновиком."""

    return CreateProductUseCase(
        products=AdminProductRepository(db),
        categories=AdminCategoryRepository(db),
        brands=AdminBrandRepository(db),
    )


def get_product_usecase(db: DatabaseSession) -> GetProductUseCase:
    """Товар для редактирования."""

    return GetProductUseCase(products=AdminProductRepository(db))


def get_update_product_usecase(db: DatabaseSession) -> UpdateProductUseCase:
    """Редактирование товара."""

    return UpdateProductUseCase(
        products=AdminProductRepository(db),
        categories=AdminCategoryRepository(db),
        brands=AdminBrandRepository(db),
    )


def get_delete_product_usecase(db: DatabaseSession) -> DeleteProductUseCase:
    """Удалить товар вместе с файлами его фото."""

    return DeleteProductUseCase(products=AdminProductRepository(db))


def get_add_product_image_usecase(db: DatabaseSession) -> AddProductImageUseCase:
    """Загрузить фото и поставить его последним в галерее товара."""

    return AddProductImageUseCase(products=AdminProductRepository(db))


def get_reorder_product_images_usecase(db: DatabaseSession) -> ReorderProductImagesUseCase:
    """Расставить фото товара в новом порядке."""

    return ReorderProductImagesUseCase(products=AdminProductRepository(db))


def get_remove_product_image_usecase(db: DatabaseSession) -> RemoveProductImageUseCase:
    """Удалить фото товара из галереи и с диска."""

    return RemoveProductImageUseCase(products=AdminProductRepository(db))


def get_list_product_reviews_usecase(db: DatabaseSession) -> ListProductReviewsUseCase:
    """Отзывы товара, включая скрытые, свежие первыми."""

    return ListProductReviewsUseCase(
        products=AdminProductRepository(db),
        reviews=AdminReviewRepository(db),
    )


def get_update_review_usecase(db: DatabaseSession) -> UpdateReviewUseCase:
    """Изменить отзыв или скрыть его с сайта."""

    return UpdateReviewUseCase(reviews=AdminReviewRepository(db))


def get_delete_review_usecase(db: DatabaseSession) -> DeleteReviewUseCase:
    """Удаление отзыва."""

    return DeleteReviewUseCase(reviews=AdminReviewRepository(db))
