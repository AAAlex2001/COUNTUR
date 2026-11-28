from app.core.uploads import ImageUpload
from app.landing.admin_repo import AdminLandingRepository
from app.landing.images import replace_landing_image
from app.landing.schemas import PromotionSchema


class SetPromotionImageUseCase:
    """Изображение рекламного блока."""

    def __init__(self, landing: AdminLandingRepository) -> None:
        """Подключить главную страницу."""

        self.landing = landing

    async def execute(self, file: ImageUpload) -> PromotionSchema:
        """Заменить изображение акции."""

        promotion = await self.landing.edit_promotion()
        await replace_landing_image(file, promotion, self.landing)
        return PromotionSchema.model_validate(promotion)
