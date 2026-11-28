from app.core.uploads import remove_image
from app.landing.admin_repo import AdminLandingRepository
from app.landing.schemas import HeroSchema


class DeleteHeroImageUseCase:
    """Удаление изображения первого экрана."""

    def __init__(self, landing: AdminLandingRepository) -> None:
        """Подключить главную страницу."""

        self.landing = landing

    async def execute(self) -> HeroSchema:
        """Удалить изображение первого экрана."""

        hero = await self.landing.lock_hero()
        if hero is None:
            return HeroSchema()

        if hero.image_path is not None:
            previous_path = hero.image_path
            hero.image_path = None
            await self.landing.save(hero)
            remove_image(previous_path)
        return HeroSchema.model_validate(hero)
