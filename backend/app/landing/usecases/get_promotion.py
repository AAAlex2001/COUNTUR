"""Рекламный блок главной страницы."""

from app.landing.repo import LandingRepository
from app.landing.schemas import PromotionOut


class GetPromotionUseCase:
    """Показать активную акцию."""

    def __init__(self, landing: LandingRepository) -> None:
        """Подключить главную страницу."""

        self.landing = landing

    async def execute(self) -> PromotionOut | None:
        """Показать акцию, только если она включена."""

        promotion = await self.landing.get_promotion()
        if promotion is None or not promotion.is_visible:
            return None

        return PromotionOut.from_promotion(promotion)
