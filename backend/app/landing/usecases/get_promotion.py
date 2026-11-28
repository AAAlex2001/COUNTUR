from app.landing.repo import LandingRepository
from app.landing.schemas import PromotionSchema


class GetPromotionUseCase:
    """Показать активную акцию."""

    def __init__(self, landing: LandingRepository) -> None:
        """Подключить настройки главной страницы."""

        self.landing = landing

    async def execute(self) -> PromotionSchema | None:
        """Показать активную акцию."""

        promotion = await self.landing.get_promotion()
        if promotion is None or not promotion.is_visible:
            return None

        return PromotionSchema.model_validate(promotion)
