"""Замена изображения рекламного блока."""

from app.core.uploads import ImageUpload, remove_image, save_image
from app.landing.admin_repo import AdminLandingRepository
from app.landing.schemas import PromotionOut


class SetPromotionImageUseCase:
    """Заменить изображение рекламного блока."""

    def __init__(self, landing: AdminLandingRepository) -> None:
        """Подключить главную страницу."""

        self.landing = landing

    async def execute(self, file: ImageUpload) -> PromotionOut:
        """Сохранить новую картинку и удалить прежний файл."""

        promotion = await self.landing.lock_or_create_promotion()
        previous_path = promotion.image_path

        new_path = await save_image(file, "landing")
        promotion.image_path = new_path
        try:
            await self.landing.save(promotion)
        except Exception:
            remove_image(new_path)
            raise

        remove_image(previous_path)
        return PromotionOut.from_promotion(promotion)
