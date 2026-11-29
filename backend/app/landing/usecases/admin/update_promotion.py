"""Сохранение текстов рекламного блока."""

from app.landing.admin_repo import AdminLandingRepository
from app.landing.admin_schemas import AdminPromotionIn
from app.landing.schemas import PromotionOut


class UpdatePromotionUseCase:
    """Обновить рекламный блок."""

    def __init__(self, landing: AdminLandingRepository) -> None:
        """Подключить главную страницу."""

        self.landing = landing

    async def execute(self, payload: AdminPromotionIn) -> PromotionOut:
        """Сохранить тексты и показ акции. Картинка остаётся прежней."""

        promotion = await self.landing.lock_or_create_promotion()

        promotion.label = payload.label
        promotion.title = payload.title
        promotion.text = payload.text
        promotion.button_label = payload.button_label
        promotion.button_url = payload.button_url
        promotion.is_visible = payload.is_visible
        await self.landing.save(promotion)

        return PromotionOut.from_promotion(promotion)
