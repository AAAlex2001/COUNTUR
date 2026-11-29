"""Тексты первого экрана для редактирования."""

from app.landing.admin_repo import AdminLandingRepository
from app.landing.schemas import HeroContentOut


class GetAdminHeroContentUseCase:
    """Открыть настройки первого экрана."""

    def __init__(self, landing: AdminLandingRepository) -> None:
        """Подключить главную страницу."""

        self.landing = landing

    async def execute(self) -> HeroContentOut:
        """Показать тексты первого экрана."""

        content = await self.landing.get_hero_content()

        return HeroContentOut.from_content(content)
