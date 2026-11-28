from typing import Annotated

from fastapi import APIRouter, Depends, Query, UploadFile, status

from app.admin.dependencies import require_admin
from app.catalog.admin_dependencies import (
    get_add_product_image_usecase,
    get_create_attribute_usecase,
    get_create_brand_usecase,
    get_create_category_usecase,
    get_create_product_usecase,
    get_delete_attribute_usecase,
    get_delete_brand_usecase,
    get_delete_category_usecase,
    get_delete_product_usecase,
    get_delete_review_usecase,
    get_list_brands_usecase,
    get_list_categories_usecase,
    get_list_product_reviews_usecase,
    get_list_products_usecase,
    get_product_usecase,
    get_remove_product_image_usecase,
    get_reorder_product_images_usecase,
    get_update_attribute_usecase,
    get_update_brand_usecase,
    get_update_category_usecase,
    get_update_product_usecase,
    get_update_review_usecase,
)
from app.catalog.admin_schemas import (
    AdminCatalogQuery,
    AttributeCreateSchema,
    AttributeUpdateSchema,
    BrandCreateSchema,
    BrandUpdateSchema,
    CategoryAdminSchema,
    CategoryCreateSchema,
    CategoryUpdateSchema,
    ImageOrderSchema,
    ProductAdminListSchema,
    ProductAdminSchema,
    ProductCreateSchema,
    ProductUpdateSchema,
    ReviewAdminListSchema,
    ReviewAdminSchema,
    ReviewUpdateSchema,
)
from app.catalog.product_details import BrandSchema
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

router = APIRouter(
    prefix="/admin",
    tags=["admin: catalog"],
    dependencies=[Depends(require_admin)],
)


@router.get("/categories")
async def list_categories(
    usecase: Annotated[ListCategoriesUseCase, Depends(get_list_categories_usecase)],
) -> list[CategoryAdminSchema]:
    """Все категории вместе с параметрами."""

    return await usecase.execute()


@router.post("/categories", status_code=status.HTTP_201_CREATED)
async def create_category(
    payload: CategoryCreateSchema,
    usecase: Annotated[CreateCategoryUseCase, Depends(get_create_category_usecase)],
) -> CategoryAdminSchema:
    """Создание категории."""

    return await usecase.execute(payload)


@router.patch("/categories/{category_id}")
async def update_category(
    payload: CategoryUpdateSchema,
    category_id: int,
    usecase: Annotated[UpdateCategoryUseCase, Depends(get_update_category_usecase)],
) -> CategoryAdminSchema:
    """Частичное обновление категории."""

    return await usecase.execute(category_id, payload)


@router.delete("/categories/{category_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_category(
    category_id: int,
    usecase: Annotated[DeleteCategoryUseCase, Depends(get_delete_category_usecase)],
) -> None:
    """Удаление категории."""

    await usecase.execute(category_id)


@router.post("/categories/{category_id}/attributes", status_code=status.HTTP_201_CREATED)
async def create_attribute(
    payload: AttributeCreateSchema,
    category_id: int,
    usecase: Annotated[CreateAttributeUseCase, Depends(get_create_attribute_usecase)],
) -> CategoryAdminSchema:
    """Добавление параметра в набор характеристик категории."""

    return await usecase.execute(category_id, payload)


@router.patch("/attributes/{attribute_id}")
async def update_attribute(
    payload: AttributeUpdateSchema,
    attribute_id: int,
    usecase: Annotated[UpdateAttributeUseCase, Depends(get_update_attribute_usecase)],
) -> CategoryAdminSchema:
    """Частичное обновление параметра категории."""

    return await usecase.execute(attribute_id, payload)


@router.delete("/attributes/{attribute_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_attribute(
    attribute_id: int,
    usecase: Annotated[DeleteAttributeUseCase, Depends(get_delete_attribute_usecase)],
) -> None:
    """Удаление параметра."""

    await usecase.execute(attribute_id)


@router.get("/brands")
async def list_brands(
    usecase: Annotated[ListBrandsUseCase, Depends(get_list_brands_usecase)],
) -> list[BrandSchema]:
    """Все бренды."""

    return await usecase.execute()


@router.post("/brands", status_code=status.HTTP_201_CREATED)
async def create_brand(
    payload: BrandCreateSchema,
    usecase: Annotated[CreateBrandUseCase, Depends(get_create_brand_usecase)],
) -> BrandSchema:
    """Создание бренда."""

    return await usecase.execute(payload)


@router.patch("/brands/{brand_id}")
async def update_brand(
    payload: BrandUpdateSchema,
    brand_id: int,
    usecase: Annotated[UpdateBrandUseCase, Depends(get_update_brand_usecase)],
) -> BrandSchema:
    """Частичное обновление бренда."""

    return await usecase.execute(brand_id, payload)


@router.delete("/brands/{brand_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_brand(
    brand_id: int,
    usecase: Annotated[DeleteBrandUseCase, Depends(get_delete_brand_usecase)],
) -> None:
    """Удаление бренда."""

    await usecase.execute(brand_id)


@router.get("/products")
async def list_products(
    query: Annotated[AdminCatalogQuery, Query()],
    usecase: Annotated[ListProductsUseCase, Depends(get_list_products_usecase)],
) -> ProductAdminListSchema:
    """Получить товары каталога."""

    return await usecase.execute(query)


@router.post("/products", status_code=status.HTTP_201_CREATED)
async def create_product(
    payload: ProductCreateSchema,
    usecase: Annotated[CreateProductUseCase, Depends(get_create_product_usecase)],
) -> ProductAdminSchema:
    """Создание товара."""

    return await usecase.execute(payload)


@router.get("/products/{product_id}")
async def get_product(
    product_id: int,
    usecase: Annotated[GetProductUseCase, Depends(get_product_usecase)],
) -> ProductAdminSchema:
    """Товар для редактирования."""

    return await usecase.execute(product_id)


@router.patch("/products/{product_id}")
async def update_product(
    payload: ProductUpdateSchema,
    product_id: int,
    usecase: Annotated[UpdateProductUseCase, Depends(get_update_product_usecase)],
) -> ProductAdminSchema:
    """Частичное обновление товара."""

    return await usecase.execute(product_id, payload)


@router.delete("/products/{product_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_product(
    product_id: int,
    usecase: Annotated[DeleteProductUseCase, Depends(get_delete_product_usecase)],
) -> None:
    """Удаление товара вместе с фото."""

    await usecase.execute(product_id)


@router.post("/products/{product_id}/images", status_code=status.HTTP_201_CREATED)
async def upload_product_image(
    file: UploadFile,
    product_id: int,
    usecase: Annotated[AddProductImageUseCase, Depends(get_add_product_image_usecase)],
) -> ProductAdminSchema:
    """Загрузка фото товара."""

    return await usecase.execute(product_id, file)


@router.put("/products/{product_id}/images/order")
async def reorder_product_images(
    payload: ImageOrderSchema,
    product_id: int,
    usecase: Annotated[ReorderProductImagesUseCase, Depends(get_reorder_product_images_usecase)],
) -> ProductAdminSchema:
    """Новый порядок фото."""

    return await usecase.execute(product_id, payload.image_ids)


@router.delete("/products/{product_id}/images/{image_id}")
async def delete_product_image(
    image_id: int,
    product_id: int,
    usecase: Annotated[RemoveProductImageUseCase, Depends(get_remove_product_image_usecase)],
) -> ProductAdminSchema:
    """Удаление фото товара."""

    return await usecase.execute(product_id, image_id)


@router.get("/products/{product_id}/reviews")
async def list_product_reviews(
    product_id: int,
    usecase: Annotated[ListProductReviewsUseCase, Depends(get_list_product_reviews_usecase)],
    limit: Annotated[int, Query(ge=1, le=50)] = 10,
    offset: Annotated[int, Query(ge=0)] = 0,
) -> ReviewAdminListSchema:
    """Отзывы товара, включая скрытые, свежие первыми."""

    return await usecase.execute(product_id, limit, offset)


@router.patch("/reviews/{review_id}")
async def update_review(
    payload: ReviewUpdateSchema,
    review_id: int,
    usecase: Annotated[UpdateReviewUseCase, Depends(get_update_review_usecase)],
) -> ReviewAdminSchema:
    """Частичное обновление отзыва."""

    return await usecase.execute(review_id, payload)


@router.delete("/reviews/{review_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_review(
    review_id: int,
    usecase: Annotated[DeleteReviewUseCase, Depends(get_delete_review_usecase)],
) -> None:
    """Удаление отзыва."""

    await usecase.execute(review_id)
