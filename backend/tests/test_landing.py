"""Тесты сценариев главной страницы без БД."""

import asyncio
from io import BytesIO
from pathlib import Path

import pytest
from fastapi import UploadFile
from PIL import Image

from app.core import uploads
from app.core.config import Settings
from app.core.exceptions import UploadError
from app.landing.admin_schemas import AdminHeroContentIn, AdminHeroStatisticIn, AdminPromotionIn
from app.landing.models import Hero, HeroContent, Promotion
from app.landing.schemas import HeroStatisticOut
from app.landing.usecases.admin.delete_hero_image import DeleteHeroImageUseCase
from app.landing.usecases.admin.set_hero_image import SetHeroImageUseCase
from app.landing.usecases.admin.set_promotion_image import SetPromotionImageUseCase
from app.landing.usecases.admin.update_hero_content import UpdateHeroContentUseCase
from app.landing.usecases.admin.update_promotion import UpdatePromotionUseCase


class FakeRepository:
    """Единственная строка блока главной в памяти: подходит и для первого экрана, и для рекламы."""

    def __init__(self) -> None:
        self.item = None

    async def lock_hero(self):
        return self.item

    async def lock_or_create_hero(self):
        if self.item is None:
            return Hero(id=1)
        return self.item

    async def get_hero_content(self):
        return self.item

    async def lock_or_create_promotion(self):
        if self.item is None:
            self.item = Promotion(
                label="", title="", text="", button_label="", button_url="", is_visible=False
            )
        return self.item

    async def save(self, item):
        self.item = item


def make_upload(content: bytes) -> UploadFile:
    return UploadFile(file=BytesIO(content), filename="image.png")


def png_bytes() -> bytes:
    buffer = BytesIO()
    Image.new("RGB", (20, 20), (20, 200, 240)).save(buffer, format="PNG")

    return buffer.getvalue()


@pytest.fixture
def media_dir(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> Path:
    settings = Settings(
        database_url="postgresql+asyncpg://test:test@localhost:5432/test",
        jwt_secret="test-jwt-secret-not-for-production-123456",
        admin_password="test-admin-password",
        media_dir=str(tmp_path),
    )
    monkeypatch.setattr(uploads, "get_settings", lambda: settings)

    return tmp_path


def test_new_hero_image_replaces_previous_file(media_dir: Path) -> None:
    heroes = FakeRepository()
    usecase = SetHeroImageUseCase(heroes)

    first = asyncio.run(usecase.execute(make_upload(png_bytes())))
    first_path = heroes.item.image_path
    assert first.image_url == f"/media/{first_path}"
    second = asyncio.run(usecase.execute(make_upload(png_bytes())))

    second_path = heroes.item.image_path
    assert first_path != second_path
    assert not (media_dir / first_path).exists()
    assert (media_dir / second_path).exists()
    assert second.image_url == f"/media/{second_path}"


def test_hero_rejects_file_that_is_not_an_image(media_dir: Path) -> None:
    heroes = FakeRepository()

    with pytest.raises(UploadError):
        asyncio.run(SetHeroImageUseCase(heroes).execute(make_upload(b"not an image")))

    assert heroes.item is None
    assert list(media_dir.iterdir()) == []


@pytest.mark.parametrize("usecase", [SetHeroImageUseCase, SetPromotionImageUseCase])
def test_failed_image_update_keeps_previous_file(usecase, media_dir: Path, monkeypatch) -> None:
    blocks = FakeRepository()
    editor = usecase(blocks)
    asyncio.run(editor.execute(make_upload(png_bytes())))
    previous = media_dir / blocks.item.image_path

    async def fail_to_save(block):
        raise RuntimeError("Не удалось сохранить")

    monkeypatch.setattr(blocks, "save", fail_to_save)
    with pytest.raises(RuntimeError, match="Не удалось сохранить"):
        asyncio.run(editor.execute(make_upload(png_bytes())))

    assert list(previous.parent.iterdir()) == [previous]


def test_delete_hero_image_clears_path_and_file(media_dir: Path) -> None:
    heroes = FakeRepository()
    asyncio.run(SetHeroImageUseCase(heroes).execute(make_upload(png_bytes())))
    image_path = media_dir / heroes.item.image_path

    deleted = asyncio.run(DeleteHeroImageUseCase(heroes).execute())

    assert deleted.image_url is None
    assert not image_path.exists()


def test_delete_hero_image_when_hero_is_absent_returns_empty_image() -> None:
    heroes = FakeRepository()

    result = asyncio.run(DeleteHeroImageUseCase(heroes).execute())

    assert result.image_url is None
    assert heroes.item is None


def test_promotion_update_keeps_image_and_image_keeps_texts(media_dir: Path) -> None:
    promotions = FakeRepository()
    payload = AdminPromotionIn(title="До −30% на видеокарты", is_visible=True)

    asyncio.run(UpdatePromotionUseCase(promotions).execute(payload))
    with_image = asyncio.run(SetPromotionImageUseCase(promotions).execute(make_upload(png_bytes())))

    assert with_image.title == "До −30% на видеокарты"
    assert with_image.is_visible is True

    hidden = asyncio.run(
        UpdatePromotionUseCase(promotions).execute(AdminPromotionIn(title="Новая акция"))
    )

    assert hidden.title == "Новая акция"
    assert hidden.is_visible is False
    assert hidden.image_url == with_image.image_url
    assert (media_dir / promotions.item.image_path).exists()


def test_clear_hero_text_and_remove_empty_statistics():
    repository = FakeRepository()
    repository.item = HeroContent(title="Предыдущий заголовок")
    content = AdminHeroContentIn(
        is_visible=False,
        title="",
        overline="",
        description="Новый подзаголовок",
        catalog_button_label="Каталог",
        support_button_label="",
        image_alt="",
        image_badge="",
        statistics=[
            AdminHeroStatisticIn(value="", label=""),
            AdminHeroStatisticIn(value="24/7", label="Поддержка"),
        ],
    )

    saved = asyncio.run(UpdateHeroContentUseCase(repository).execute(content))

    assert saved.title == ""
    assert saved.description == "Новый подзаголовок"
    assert saved.is_visible is False
    assert saved.statistics == [HeroStatisticOut(value="24/7", label="Поддержка")]
