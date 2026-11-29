"""Блоки главной страницы для покупателя."""

from typing import Annotated

from fastapi import APIRouter, Depends

from app.landing.dependencies import (
    get_hero_content_usecase,
    get_hero_usecase,
    get_promotion_usecase,
)
from app.landing.schemas import HeroContentOut, HeroOut, PromotionOut
from app.landing.usecases.get_hero import GetHeroUseCase
from app.landing.usecases.get_hero_content import GetHeroContentUseCase
from app.landing.usecases.get_promotion import GetPromotionUseCase

router = APIRouter(prefix="/landing", tags=["landing"])


@router.get("/hero")
async def get_hero(usecase: Annotated[GetHeroUseCase, Depends(get_hero_usecase)]) -> HeroOut:
    """Показать первый экран."""

    return await usecase.execute()


@router.get("/hero/content")
async def get_hero_content(
    usecase: Annotated[GetHeroContentUseCase, Depends(get_hero_content_usecase)],
) -> HeroContentOut:
    """Показать тексты первого экрана."""

    return await usecase.execute()


@router.get("/promotion")
async def get_promotion(
    usecase: Annotated[GetPromotionUseCase, Depends(get_promotion_usecase)],
) -> PromotionOut | None:
    """Показать активную акцию."""

    return await usecase.execute()
