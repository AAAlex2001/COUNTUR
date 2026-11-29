"""Настройки рекламного блока для редактирования."""

from app.landing.admin_repo import AdminLandingRepository
from app.landing.schemas import PromotionOut


class GetAdminPromotionUseCase:
    """Открыть настройки акции."""

    def __init__(self, landing: AdminLandingRepository) -> None:
        """Подключить главную страницу."""

        self.landing = landing

    async def execute(self) -> PromotionOut:
        """Показать акцию, даже скрытую; пустую — пока её не настроили."""

        promotion = await self.landing.get_promotion()
        if promotion is None:
            return PromotionOut()

        return PromotionOut.from_promotion(promotion)
