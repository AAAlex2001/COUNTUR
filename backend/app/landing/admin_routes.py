from typing import Annotated

from fastapi import APIRouter, Depends, UploadFile

from app.admin.dependencies import require_admin
from app.landing.admin_dependencies import (
    get_delete_hero_image_usecase,
    get_hero_content_usecase,
    get_promotion_usecase,
    get_set_hero_image_usecase,
    get_set_promotion_image_usecase,
    get_update_hero_content_usecase,
    get_update_promotion_usecase,
)
from app.landing.admin_schemas import HeroContentUpdateSchema, PromotionUpdateSchema
from app.landing.schemas import (
    HeroContentSchema,
    HeroSchema,
    PromotionSchema,
)
from app.landing.usecases.admin.delete_hero_image import DeleteHeroImageUseCase
from app.landing.usecases.admin.get_admin_promotion import GetAdminPromotionUseCase
from app.landing.usecases.admin.get_hero_content import GetHeroContentUseCase
from app.landing.usecases.admin.set_hero_image import SetHeroImageUseCase
from app.landing.usecases.admin.set_promotion_image import SetPromotionImageUseCase
from app.landing.usecases.admin.update_hero_content import UpdateHeroContentUseCase
from app.landing.usecases.admin.update_promotion import UpdatePromotionUseCase

router = APIRouter(
    prefix="/admin/landing",
    tags=["admin: landing"],
    dependencies=[Depends(require_admin)],
)


@router.get("/hero/content")
async def get_hero_content(
    usecase: Annotated[GetHeroContentUseCase, Depends(get_hero_content_usecase)],
) -> HeroContentSchema:
    """Показать тексты экрана."""

    return await usecase.execute()


@router.put("/hero/content")
async def update_hero_content(
    payload: HeroContentUpdateSchema,
    usecase: Annotated[UpdateHeroContentUseCase, Depends(get_update_hero_content_usecase)],
) -> HeroContentSchema:
    """Обновить первый экран."""

    return await usecase.execute(payload)


@router.put("/hero/image")
async def set_hero_image(
    file: UploadFile,
    usecase: Annotated[SetHeroImageUseCase, Depends(get_set_hero_image_usecase)],
) -> HeroSchema:
    """Заменить изображение первого экрана."""

    return await usecase.execute(file)


@router.delete("/hero/image")
async def delete_hero_image(
    usecase: Annotated[DeleteHeroImageUseCase, Depends(get_delete_hero_image_usecase)],
) -> HeroSchema:
    """Удалить изображение первого экрана."""

    return await usecase.execute()


@router.get("/promotion")
async def get_promotion(
    usecase: Annotated[GetAdminPromotionUseCase, Depends(get_promotion_usecase)],
) -> PromotionSchema:
    """Открыть настройки акции."""

    return await usecase.execute()


@router.put("/promotion")
async def update_promotion(
    payload: PromotionUpdateSchema,
    usecase: Annotated[UpdatePromotionUseCase, Depends(get_update_promotion_usecase)],
) -> PromotionSchema:
    """Сохранить настройки акции."""

    return await usecase.execute(payload)


@router.put("/promotion/image")
async def set_promotion_image(
    file: UploadFile,
    usecase: Annotated[SetPromotionImageUseCase, Depends(get_set_promotion_image_usecase)],
) -> PromotionSchema:
    """Заменить изображение акции."""

    return await usecase.execute(file)
