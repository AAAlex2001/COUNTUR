"""Изменение блоков главной страницы в панели управления."""

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.landing.models import Hero, HeroContent, Promotion

HERO_CONTENT_ID = 1


class AdminLandingRepository:
    """Управление главной страницей."""

    def __init__(self, db: AsyncSession) -> None:
        """Подключить сессию базы."""

        self.db = db

    async def lock_hero(self) -> Hero | None:
        """Найти первый экран и заблокировать строку, чтобы две замены картинки не потеряли файл."""

        query = select(Hero).order_by(Hero.id).limit(1).with_for_update()
        return await self.db.scalar(query)

    async def lock_or_create_hero(self) -> Hero:
        """Заблокировать первый экран, а если строки ещё нет — добавить её с id=1."""

        hero = await self.lock_hero()
        if hero is None:
            hero = Hero(id=1)
            self.db.add(hero)

        return hero

    async def get_hero_content(self) -> HeroContent:
        """Получить тексты первого экрана."""

        query = select(HeroContent).where(HeroContent.id == HERO_CONTENT_ID)
        result = await self.db.scalars(query)
        return result.one()

    async def get_promotion(self) -> Promotion | None:
        """Найти рекламный блок."""

        query = select(Promotion).order_by(Promotion.id).limit(1)
        return await self.db.scalar(query)

    async def lock_or_create_promotion(self) -> Promotion:
        """Заблокировать рекламный блок, а если строки ещё нет — добавить пустую с id=1."""

        query = select(Promotion).order_by(Promotion.id).limit(1).with_for_update()
        promotion = await self.db.scalar(query)
        if promotion is None:
            promotion = Promotion(id=1)
            self.db.add(promotion)

        return promotion

    async def save(self, block: Hero | HeroContent | Promotion) -> None:
        """Сохранить блок главной."""

        self.db.add(block)
        await self.db.commit()
