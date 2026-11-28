from app.core.uploads import ImageUpload
from app.landing.admin_repo import AdminLandingRepository
from app.landing.images import replace_landing_image
from app.landing.schemas import HeroSchema


class SetHeroImageUseCase:
    """Изображение первого экрана."""

    def __init__(self, landing: AdminLandingRepository) -> None:
        """Подключить главную страницу."""

        self.landing = landing

    async def execute(self, file: ImageUpload) -> HeroSchema:
        """Заменить изображение первого экрана."""

        hero = await self.landing.edit_hero()
        await replace_landing_image(file, hero, self.landing)
        return HeroSchema.model_validate(hero)
