from app.landing.admin_repo import AdminLandingRepository
from app.landing.schemas import PromotionSchema


class GetAdminPromotionUseCase:
    """Открыть настройки акции."""

    def __init__(self, landing: AdminLandingRepository) -> None:
        """Подключить настройки главной страницы."""

        self.landing = landing

    async def execute(self) -> PromotionSchema:
        """Открыть настройки акции."""

        promotion = await self.landing.get_promotion()
        if promotion is None:
            return PromotionSchema()

        return PromotionSchema.model_validate(promotion)
