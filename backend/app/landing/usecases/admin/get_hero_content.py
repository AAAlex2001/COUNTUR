from app.landing.admin_repo import AdminLandingRepository
from app.landing.schemas import HeroContentSchema


class GetHeroContentUseCase:
    """Содержимое первого экрана для редактирования."""

    def __init__(self, landing: AdminLandingRepository) -> None:
        """Подключить главную страницу."""

        self.landing = landing

    async def execute(self) -> HeroContentSchema:
        """Открыть настройки первого экрана."""

        content = await self.landing.get_hero_content()
        return HeroContentSchema.model_validate(content)
