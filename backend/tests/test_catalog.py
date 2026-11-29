"""Тесты правил каталога без БД."""

import asyncio
from datetime import UTC, datetime
from decimal import Decimal
from unittest.mock import AsyncMock

import pytest
from pydantic import ValidationError

from app.catalog.admin_schemas import AdminProductCreateIn, AdminProductUpdateIn, AdminSpecIn
from app.catalog.exceptions import InvalidFilterError, InvalidProductError
from app.catalog.filters_repo import natural_key
from app.catalog.models import (
    Attribute,
    Availability,
    Brand,
    Category,
    Product,
    ProductImage,
    ProductSpec,
)
from app.catalog.usecases.admin.create_product import CreateProductUseCase
from app.catalog.usecases.admin.update_product import UpdateProductUseCase
from app.catalog.usecases.get_catalog_filters import GetCatalogFiltersUseCase
from app.catalog.validators import (
    apply_specs,
    parse_spec_filters,
    validate_price_range,
    validate_prices,
    validate_publishable,
    validate_specs,
)
from app.core.slugs import free_slug, numbered_slug
from tests.fakes import make_product


def make_category() -> Category:
    """Категория «Процессоры» с двумя параметрами."""

    return Category(
        id=1,
        slug="processors",
        name="Процессоры",
        attributes=[
            Attribute(id=10, group="Основные", name="Сокет", sort_order=1),
            Attribute(id=11, group="Основные", name="Количество ядер", sort_order=2),
        ],
    )


def test_parse_spec_filters_groups_values_by_attribute() -> None:
    filters = parse_spec_filters(["10:LGA 1700", "10:AM5", "11:24", "12:16:9"])

    assert filters == {10: ["LGA 1700", "AM5"], 11: ["24"], 12: ["16:9"]}


@pytest.mark.parametrize("raw", ["LGA 1700", "socket:AM5", "10:", ":AM5", "-1:AM5", "²:AM5"])
def test_parse_spec_filters_rejects_malformed_filter(raw: str) -> None:
    with pytest.raises(InvalidFilterError):
        parse_spec_filters([raw])


def test_validate_price_range() -> None:
    validate_price_range(None, Decimal("100"))
    validate_price_range(Decimal("100"), Decimal("100"))

    with pytest.raises(InvalidFilterError):
        validate_price_range(Decimal("200"), Decimal("100"))


def test_validate_prices_requires_old_price_above_price() -> None:
    validate_prices(Decimal("100"), None)
    validate_prices(Decimal("100"), Decimal("120"))

    with pytest.raises(InvalidProductError):
        validate_prices(Decimal("100"), Decimal("100"))


def test_validate_specs_returns_values_by_attribute() -> None:
    specs = [
        AdminSpecIn(attribute_id=10, value=" LGA 1700 "),
        AdminSpecIn(attribute_id=11, value="24"),
    ]

    assert validate_specs(make_category(), specs) == {10: "LGA 1700", 11: "24"}


def test_validate_specs_rejects_foreign_and_duplicate_attributes() -> None:
    category = make_category()

    with pytest.raises(InvalidProductError):
        validate_specs(category, [AdminSpecIn(attribute_id=99, value="x")])

    with pytest.raises(InvalidProductError):
        validate_specs(
            category,
            [
                AdminSpecIn(attribute_id=10, value="AM5"),
                AdminSpecIn(attribute_id=10, value="AM4"),
            ],
        )


def test_apply_specs_updates_existing_rows_in_place() -> None:
    socket = ProductSpec(attribute_id=10, value="AM4")
    cores = ProductSpec(attribute_id=11, value="6")
    product = make_product(1)
    product.specs = [socket, cores]

    apply_specs(product, {10: "AM5", 12: "DDR5"})

    saved = [(spec.attribute_id, spec.value) for spec in product.specs]

    assert saved == [(10, "AM5"), (12, "DDR5")]
    assert product.specs[0] is socket


def test_validate_publishable_requires_image_and_specs() -> None:
    product = make_product(1)

    with pytest.raises(InvalidProductError):
        validate_publishable(product)

    product.images = [ProductImage(path="products/a.jpg")]

    with pytest.raises(InvalidProductError):
        validate_publishable(product)

    product.specs = [ProductSpec(attribute_id=10, value="AM5")]

    validate_publishable(product)


def test_natural_key_sorts_numbers_by_value() -> None:
    values = ["16 ГБ", "8 ГБ", "32 ГБ", "DDR5", "ddr4"]

    assert sorted(values, key=natural_key) == ["8 ГБ", "16 ГБ", "32 ГБ", "ddr4", "DDR5"]


def test_product_discount_and_main_image() -> None:
    product = Product(price=Decimal("42990"), old_price=Decimal("49990"))
    product.images = [
        ProductImage(path="products/main.jpg"),
        ProductImage(path="products/side.jpg"),
    ]

    assert product.discount_percent == 14
    assert product.image_url == "/media/products/main.jpg"

    plain = Product(price=Decimal("100"), old_price=None)

    assert plain.discount_percent is None
    assert plain.image_url is None


def test_product_patch_preserves_omitted_fields_and_applies_empty_values() -> None:
    product = make_product(1, stock_quantity=2, status="draft")
    product.highlights = ["DDR5"]
    product.old_price = Decimal("1200")
    products = AsyncMock()
    products.lock_by_id.return_value = product
    products.save.return_value = product
    update = UpdateProductUseCase(products, AsyncMock(), AsyncMock())

    result = asyncio.run(
        update.execute(
            product.id,
            AdminProductUpdateIn(
                old_price=None,
                price=0,
                stock_quantity=0,
                highlights=[],
                is_hit=False,
            ),
        )
    )

    assert result.sku == "SKU-1"
    assert result.old_price is None
    assert result.price == 0
    assert result.stock_quantity == 0
    assert result.availability == Availability.OUT_OF_STOCK
    assert result.highlights == []
    assert result.is_hit is False


def test_product_creation_with_zero_stock_is_not_in_stock() -> None:
    categories = AsyncMock()
    categories.get_by_id.return_value = make_category()
    products = AsyncMock()

    def save_product(product: Product) -> Product:
        product.id = 1
        product.category = categories.get_by_id.return_value
        product.reviews_count = 0
        product.created_at = datetime.now(UTC)
        product.updated_at = product.created_at
        return product

    products.add.side_effect = save_product
    create = CreateProductUseCase(products, categories, AsyncMock())

    result = asyncio.run(
        create.execute(
            AdminProductCreateIn(
                name="Товар без остатка",
                category_id=1,
                price=Decimal("100"),
                stock_quantity=0,
            )
        )
    )

    assert result.stock_quantity == 0
    assert result.availability == Availability.OUT_OF_STOCK


def test_product_patch_rejects_clearing_required_price() -> None:
    products = AsyncMock()
    update = UpdateProductUseCase(products, AsyncMock(), AsyncMock())
    products.lock_by_id.return_value = make_product(1)

    with pytest.raises(InvalidProductError, match="price"):
        asyncio.run(update.execute(1, AdminProductUpdateIn(price=None)))
    products.save.assert_not_awaited()


def test_category_filter_options_keep_only_available_values() -> None:
    categories = AsyncMock()
    categories.get_by_slug.return_value = make_category()
    options = AsyncMock()
    options.price_bounds.return_value = (Decimal("100"), Decimal("200"))
    options.list_brands.return_value = []
    options.list_spec_values.return_value = {11: ["8", "16"]}

    filters = asyncio.run(GetCatalogFiltersUseCase(categories, options).execute("processors"))

    options.list_spec_values.assert_awaited_once_with(1)
    assert (filters.price_min, filters.price_max) == (Decimal("100"), Decimal("200"))
    assert [(attribute.name, attribute.values) for attribute in filters.attributes] == [
        ("Количество ядер", ["8", "16"])
    ]


def test_truncated_slug_does_not_end_or_join_with_a_hyphen() -> None:
    assert numbered_slug("abc-d-ef", 6, 1) == "abc-d"
    assert numbered_slug("abc-d-ef", 6, 2) == "abc-2"


def test_free_slug_skips_taken_addresses() -> None:
    db = AsyncMock()
    db.scalars.return_value = ["ryzen", "ryzen-2"]

    assert asyncio.run(free_slug(db, Brand(name="Ryzen"), "ryzen")) == "ryzen-3"

    db.scalars.return_value = []
    assert asyncio.run(free_slug(db, Brand(name="Ryzen"), "ryzen")) == "ryzen"


def test_blank_spec_value_is_rejected() -> None:
    with pytest.raises(ValidationError):
        AdminSpecIn(attribute_id=10, value="   ")
