from app.landing.repo import LandingRepository
from app.landing.schemas import HeroContentSchema


class GetHeroContentUseCase:
    """Показать тексты экрана."""

    def __init__(self, landing: LandingRepository) -> None:
        """Подключить настройки главной страницы."""

        self.landing = landing

    async def execute(self) -> HeroContentSchema:
        """Показать тексты экрана."""

        content = await self.landing.get_hero_content()
        return HeroContentSchema.model_validate(content)
