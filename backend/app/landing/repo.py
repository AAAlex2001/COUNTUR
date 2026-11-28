from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.landing.models import Hero, HeroContent, Promotion

HERO_CONTENT_ID = 1
FIRST_HERO = select(Hero).order_by(Hero.id).limit(1)
FIRST_PROMOTION = select(Promotion).order_by(Promotion.id).limit(1)


class LandingRepository:
    """Содержимое главной страницы."""

    def __init__(self, db: AsyncSession) -> None:
        """Подключить сессию базы."""

        self.db = db

    async def get_hero(self) -> Hero | None:
        """Получить первый экран."""

        return await self.db.scalar(FIRST_HERO)

    async def get_hero_content(self) -> HeroContent:
        """Получить тексты первого экрана."""

        query = select(HeroContent).where(HeroContent.id == HERO_CONTENT_ID)
        result = await self.db.scalars(query)
        return result.one()

    async def get_promotion(self) -> Promotion | None:
        """Найти рекламный блок."""

        return await self.db.scalar(FIRST_PROMOTION)
