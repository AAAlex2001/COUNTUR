from app.landing.repo import LandingRepository
from app.landing.schemas import HeroSchema


class GetHeroUseCase:
    """Показать первый экран."""

    def __init__(self, landing: LandingRepository) -> None:
        """Подключить настройки главной страницы."""

        self.landing = landing

    async def execute(self) -> HeroSchema:
        """Показать первый экран."""

        hero = await self.landing.get_hero()
        if hero is None:
            return HeroSchema()

        return HeroSchema.model_validate(hero)
