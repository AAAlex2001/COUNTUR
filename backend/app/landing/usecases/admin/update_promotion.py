from app.landing.admin_repo import AdminLandingRepository
from app.landing.admin_schemas import PromotionUpdateSchema
from app.landing.schemas import PromotionSchema


class UpdatePromotionUseCase:
    """Настройки рекламного блока."""

    def __init__(self, landing: AdminLandingRepository) -> None:
        """Подключить главную страницу."""

        self.landing = landing

    async def execute(self, payload: PromotionUpdateSchema) -> PromotionSchema:
        """Обновить рекламный блок."""

        promotion = await self.landing.edit_promotion()
        promotion.label = payload.label
        promotion.title = payload.title
        promotion.text = payload.text
        promotion.button_label = payload.button_label
        promotion.button_url = payload.button_url
        promotion.is_visible = payload.is_visible

        await self.landing.save(promotion)
        return PromotionSchema.model_validate(promotion)
