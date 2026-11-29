"""Первый экран главной страницы."""

from app.landing.repo import LandingRepository
from app.landing.schemas import HeroOut


class GetHeroUseCase:
    """Показать первый экран."""

    def __init__(self, landing: LandingRepository) -> None:
        """Подключить главную страницу."""

        self.landing = landing

    async def execute(self) -> HeroOut:
        """Показать картинку первого экрана; пустую — пока её не загрузили."""

        hero = await self.landing.get_hero()
        if hero is None:
            return HeroOut()

        return HeroOut.from_hero(hero)
