"""Замена изображения первого экрана."""

from app.core.uploads import ImageUpload, remove_image, save_image
from app.landing.admin_repo import AdminLandingRepository
from app.landing.schemas import HeroOut


class SetHeroImageUseCase:
    """Заменить изображение первого экрана."""

    def __init__(self, landing: AdminLandingRepository) -> None:
        """Подключить главную страницу."""

        self.landing = landing

    async def execute(self, file: ImageUpload) -> HeroOut:
        """Сохранить новую картинку и удалить прежний файл."""

        hero = await self.landing.lock_or_create_hero()
        previous_path = hero.image_path

        new_path = await save_image(file, "landing")
        hero.image_path = new_path
        try:
            await self.landing.save(hero)
        except Exception:
            remove_image(new_path)
            raise

        remove_image(previous_path)
        return HeroOut.from_hero(hero)
