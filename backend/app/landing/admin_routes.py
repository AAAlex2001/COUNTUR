"""Редактирование главной страницы в панели управления."""

from typing import Annotated

from fastapi import APIRouter, Depends, UploadFile

from app.admin.dependencies import require_admin
from app.landing.admin_dependencies import (
    get_admin_hero_content_usecase,
    get_admin_promotion_usecase,
    get_delete_hero_image_usecase,
    get_set_hero_image_usecase,
    get_set_promotion_image_usecase,
    get_update_hero_content_usecase,
    get_update_promotion_usecase,
)
from app.landing.admin_schemas import AdminHeroContentIn, AdminPromotionIn
from app.landing.schemas import HeroContentOut, HeroOut, PromotionOut
from app.landing.usecases.admin.delete_hero_image import DeleteHeroImageUseCase
from app.landing.usecases.admin.get_admin_hero_content import GetAdminHeroContentUseCase
from app.landing.usecases.admin.get_admin_promotion import GetAdminPromotionUseCase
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
    usecase: Annotated[GetAdminHeroContentUseCase, Depends(get_admin_hero_content_usecase)],
) -> HeroContentOut:
    """Показать тексты первого экрана."""

    return await usecase.execute()


@router.put("/hero/content")
async def update_hero_content(
    payload: AdminHeroContentIn,
    usecase: Annotated[UpdateHeroContentUseCase, Depends(get_update_hero_content_usecase)],
) -> HeroContentOut:
    """Обновить первый экран."""

    return await usecase.execute(payload)


@router.put("/hero/image")
async def set_hero_image(
    file: UploadFile,
    usecase: Annotated[SetHeroImageUseCase, Depends(get_set_hero_image_usecase)],
) -> HeroOut:
    """Заменить изображение первого экрана."""

    return await usecase.execute(file)


@router.delete("/hero/image")
async def delete_hero_image(
    usecase: Annotated[DeleteHeroImageUseCase, Depends(get_delete_hero_image_usecase)],
) -> HeroOut:
    """Удалить изображение первого экрана."""

    return await usecase.execute()


@router.get("/promotion")
async def get_promotion(
    usecase: Annotated[GetAdminPromotionUseCase, Depends(get_admin_promotion_usecase)],
) -> PromotionOut:
    """Открыть настройки акции."""

    return await usecase.execute()


@router.put("/promotion")
async def update_promotion(
    payload: AdminPromotionIn,
    usecase: Annotated[UpdatePromotionUseCase, Depends(get_update_promotion_usecase)],
) -> PromotionOut:
    """Сохранить настройки акции."""

    return await usecase.execute(payload)


@router.put("/promotion/image")
async def set_promotion_image(
    file: UploadFile,
    usecase: Annotated[SetPromotionImageUseCase, Depends(get_set_promotion_image_usecase)],
) -> PromotionOut:
    """Заменить изображение акции."""

    return await usecase.execute(file)
