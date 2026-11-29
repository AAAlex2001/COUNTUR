"""Тексты первого экрана главной страницы."""

from app.landing.repo import LandingRepository
from app.landing.schemas import HeroContentOut


class GetHeroContentUseCase:
    """Показать тексты первого экрана."""

    def __init__(self, landing: LandingRepository) -> None:
        """Подключить главную страницу."""

        self.landing = landing

    async def execute(self) -> HeroContentOut:
        """Показать тексты первого экрана."""

        content = await self.landing.get_hero_content()

        return HeroContentOut.from_content(content)
