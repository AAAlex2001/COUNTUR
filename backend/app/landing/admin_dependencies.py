from app.core.database import DatabaseSession
from app.landing.admin_repo import AdminLandingRepository
from app.landing.usecases.admin.delete_hero_image import DeleteHeroImageUseCase
from app.landing.usecases.admin.get_admin_promotion import GetAdminPromotionUseCase
from app.landing.usecases.admin.get_hero_content import GetHeroContentUseCase
from app.landing.usecases.admin.set_hero_image import SetHeroImageUseCase
from app.landing.usecases.admin.set_promotion_image import SetPromotionImageUseCase
from app.landing.usecases.admin.update_hero_content import UpdateHeroContentUseCase
from app.landing.usecases.admin.update_promotion import UpdatePromotionUseCase


def get_delete_hero_image_usecase(db: DatabaseSession) -> DeleteHeroImageUseCase:
    """Удаление изображения первого экрана."""

    return DeleteHeroImageUseCase(landing=AdminLandingRepository(db))


def get_hero_content_usecase(db: DatabaseSession) -> GetHeroContentUseCase:
    """Открыть настройки первого экрана."""

    return GetHeroContentUseCase(landing=AdminLandingRepository(db))


def get_promotion_usecase(db: DatabaseSession) -> GetAdminPromotionUseCase:
    """Открыть настройки акции."""

    return GetAdminPromotionUseCase(landing=AdminLandingRepository(db))


def get_set_hero_image_usecase(db: DatabaseSession) -> SetHeroImageUseCase:
    """Изображение первого экрана."""

    return SetHeroImageUseCase(landing=AdminLandingRepository(db))


def get_set_promotion_image_usecase(db: DatabaseSession) -> SetPromotionImageUseCase:
    """Изображение рекламного блока."""

    return SetPromotionImageUseCase(landing=AdminLandingRepository(db))


def get_update_hero_content_usecase(db: DatabaseSession) -> UpdateHeroContentUseCase:
    """Настройки первого экрана."""

    return UpdateHeroContentUseCase(landing=AdminLandingRepository(db))


def get_update_promotion_usecase(db: DatabaseSession) -> UpdatePromotionUseCase:
    """Настройки рекламного блока."""

    return UpdatePromotionUseCase(landing=AdminLandingRepository(db))
