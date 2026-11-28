from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.ext.asyncio import AsyncSession

from app.catalog.exceptions import AttributeAlreadyExistsError, CategoryInUseError
from app.catalog.models import Attribute, Category, Product
from app.core.slugs import save_slug, violates_constraint


class AdminCategoryRepository:
    """Управление категориями."""

    def __init__(self, db: AsyncSession) -> None:
        """Подключить базу данных."""

        self.db = db

    async def list_all(self) -> list[Category]:
        """Все категории по порядку вместе с параметрами."""

        stmt = select(Category).order_by(Category.sort_order, Category.name)
        result = await self.db.execute(stmt)

        return list(result.scalars().all())

    async def get_by_id(self, category_id: int) -> Category | None:
        """Найти категорию."""

        return await self.db.get(Category, category_id)

    async def change_slug(self, category: Category, wanted: str) -> None:
        """Изменить адрес."""

        await save_slug(self.db, category, wanted)

    async def has_products(self, category_id: int) -> bool:
        """Есть ли в категории хоть один товар, включая черновики."""

        stmt = select(Product.id).where(Product.category_id == category_id).limit(1)

        return await self.db.scalar(stmt) is not None

    async def get_attribute(self, attribute_id: int) -> Attribute | None:
        """Найти параметр категории."""

        return await self.db.get(Attribute, attribute_id)

    async def add(self, category: Category) -> Category:
        """Создать категорию."""

        await save_slug(self.db, category, category.slug)
        await self.db.commit()

        return await self.reload(category.id)

    async def add_attribute(self, attribute: Attribute) -> Category:
        """Добавить параметр и вернуть его категорию перечитанной."""

        self.db.add(attribute)
        return await self.save(attribute.category_id)

    async def save(self, category_id: int) -> Category:
        """Сохранить категорию и её параметры."""

        try:
            await self.db.commit()
        except IntegrityError as error:
            await self.db.rollback()
            if violates_constraint(error, "uq_attributes_category_name"):
                raise AttributeAlreadyExistsError() from error
            raise

        return await self.reload(category_id)

    async def delete(self, category: Category) -> None:
        """Удалить категорию. Её параметры удаляются вместе с ней."""

        await self.db.delete(category)
        try:
            await self.db.commit()
        except IntegrityError as error:
            await self.db.rollback()
            if violates_constraint(error, "products_category_id_fkey"):
                raise CategoryInUseError() from error
            raise

    async def delete_attribute(self, attribute: Attribute) -> None:
        """Удалить параметр категории."""

        await self.db.delete(attribute)
        await self.db.commit()

    async def reload(self, category_id: int) -> Category:
        """Загрузить категорию с параметрами."""

        stmt = (
            select(Category)
            .where(Category.id == category_id)
            .execution_options(populate_existing=True)
        )
        result = await self.db.execute(stmt)

        return result.scalar_one()
