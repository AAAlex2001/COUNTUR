from app.core.database import DatabaseSession
from app.landing.repo import LandingRepository
from app.landing.usecases.get_hero import GetHeroUseCase
from app.landing.usecases.get_hero_content import GetHeroContentUseCase
from app.landing.usecases.get_promotion import GetPromotionUseCase


def get_hero_usecase(db: DatabaseSession) -> GetHeroUseCase:
    """Показать первый экран."""

    return GetHeroUseCase(landing=LandingRepository(db))


def get_hero_content_usecase(db: DatabaseSession) -> GetHeroContentUseCase:
    """Показать тексты экрана."""

    return GetHeroContentUseCase(landing=LandingRepository(db))


def get_promotion_usecase(db: DatabaseSession) -> GetPromotionUseCase:
    """Показать активную акцию."""

    return GetPromotionUseCase(landing=LandingRepository(db))
