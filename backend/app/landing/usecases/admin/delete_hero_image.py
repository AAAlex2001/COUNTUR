"""Удаление изображения первого экрана."""

from app.core.uploads import remove_image
from app.landing.admin_repo import AdminLandingRepository
from app.landing.schemas import HeroOut


class DeleteHeroImageUseCase:
    """Удалить изображение первого экрана."""

    def __init__(self, landing: AdminLandingRepository) -> None:
        """Подключить главную страницу."""

        self.landing = landing

    async def execute(self) -> HeroOut:
        """Убрать картинку из первого экрана и удалить её файл."""

        hero = await self.landing.lock_hero()
        if hero is None or hero.image_path is None:
            return HeroOut()

        previous_path = hero.image_path
        hero.image_path = None
        await self.landing.save(hero)

        remove_image(previous_path)
        return HeroOut.from_hero(hero)
