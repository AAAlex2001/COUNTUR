from app.landing.admin_repo import AdminLandingRepository
from app.landing.admin_schemas import HeroContentUpdateSchema
from app.landing.schemas import HeroContentSchema


class UpdateHeroContentUseCase:
    """Настройки первого экрана."""

    def __init__(self, landing: AdminLandingRepository) -> None:
        """Подключить главную страницу."""

        self.landing = landing

    async def execute(self, payload: HeroContentUpdateSchema) -> HeroContentSchema:
        """Обновить первый экран."""

        content = await self.landing.get_hero_content()

        content.is_visible = payload.is_visible
        content.overline = payload.overline
        content.title = payload.title
        content.description = payload.description
        content.catalog_button_label = payload.catalog_button_label
        content.support_button_label = payload.support_button_label
        content.image_alt = payload.image_alt
        content.image_badge = payload.image_badge
        content.statistics = [
            {"value": statistic.value, "label": statistic.label}
            for statistic in payload.statistics
            if statistic.value or statistic.label
        ]

        await self.landing.save(content)
        return HeroContentSchema.model_validate(content)
