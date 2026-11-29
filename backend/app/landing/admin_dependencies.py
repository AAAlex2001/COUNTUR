"""Сборка сценариев редактирования главной страницы."""

from app.core.database import DatabaseSession
from app.landing.admin_repo import AdminLandingRepository
from app.landing.usecases.admin.delete_hero_image import DeleteHeroImageUseCase
from app.landing.usecases.admin.get_admin_hero_content import GetAdminHeroContentUseCase
from app.landing.usecases.admin.get_admin_promotion import GetAdminPromotionUseCase
from app.landing.usecases.admin.set_hero_image import SetHeroImageUseCase
from app.landing.usecases.admin.set_promotion_image import SetPromotionImageUseCase
from app.landing.usecases.admin.update_hero_content import UpdateHeroContentUseCase
from app.landing.usecases.admin.update_promotion import UpdatePromotionUseCase


def get_delete_hero_image_usecase(db: DatabaseSession) -> DeleteHeroImageUseCase:
    """Собрать сценарий удаления картинки первого экрана."""

    return DeleteHeroImageUseCase(landing=AdminLandingRepository(db))


def get_admin_hero_content_usecase(db: DatabaseSession) -> GetAdminHeroContentUseCase:
    """Собрать сценарий просмотра текстов первого экрана."""

    return GetAdminHeroContentUseCase(landing=AdminLandingRepository(db))


def get_admin_promotion_usecase(db: DatabaseSession) -> GetAdminPromotionUseCase:
    """Собрать сценарий просмотра настроек акции."""

    return GetAdminPromotionUseCase(landing=AdminLandingRepository(db))


def get_set_hero_image_usecase(db: DatabaseSession) -> SetHeroImageUseCase:
    """Собрать сценарий замены картинки первого экрана."""

    return SetHeroImageUseCase(landing=AdminLandingRepository(db))


def get_set_promotion_image_usecase(db: DatabaseSession) -> SetPromotionImageUseCase:
    """Собрать сценарий замены картинки акции."""

    return SetPromotionImageUseCase(landing=AdminLandingRepository(db))


def get_update_hero_content_usecase(db: DatabaseSession) -> UpdateHeroContentUseCase:
    """Собрать сценарий сохранения текстов первого экрана."""

    return UpdateHeroContentUseCase(landing=AdminLandingRepository(db))


def get_update_promotion_usecase(db: DatabaseSession) -> UpdatePromotionUseCase:
    """Собрать сценарий сохранения акции."""

    return UpdatePromotionUseCase(landing=AdminLandingRepository(db))
