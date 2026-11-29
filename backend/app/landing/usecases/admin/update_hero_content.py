"""Сохранение текстов первого экрана."""

from app.landing.admin_repo import AdminLandingRepository
from app.landing.admin_schemas import AdminHeroContentIn
from app.landing.schemas import HeroContentOut


class UpdateHeroContentUseCase:
    """Обновить тексты и показ первого экрана."""

    def __init__(self, landing: AdminLandingRepository) -> None:
        """Подключить главную страницу."""

        self.landing = landing

    async def execute(self, payload: AdminHeroContentIn) -> HeroContentOut:
        """Сохранить тексты первого экрана, пропустив пустые показатели."""

        content = await self.landing.get_hero_content()

        statistics = []
        for statistic in payload.statistics:
            if statistic.value or statistic.label:
                statistics.append({"value": statistic.value, "label": statistic.label})

        content.is_visible = payload.is_visible
        content.overline = payload.overline
        content.title = payload.title
        content.description = payload.description
        content.catalog_button_label = payload.catalog_button_label
        content.support_button_label = payload.support_button_label
        content.image_alt = payload.image_alt
        content.image_badge = payload.image_badge
        content.statistics = statistics
        await self.landing.save(content)

        return HeroContentOut.from_content(content)
