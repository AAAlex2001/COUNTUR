from dataclasses import dataclass
from datetime import datetime
from decimal import Decimal

from sqlalchemy import CheckConstraint, DateTime, ForeignKey, Integer, UniqueConstraint, func
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.catalog.models import Product
from app.core.base import Base


class CartItem(Base):
    """Позиция корзины покупателя: товар и его количество."""

    __tablename__ = "cart_items"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)

    user_id: Mapped[int] = mapped_column(ForeignKey("users.id", ondelete="CASCADE"), index=True)
    product_id: Mapped[int] = mapped_column(ForeignKey("products.id", ondelete="CASCADE"))
    quantity: Mapped[int] = mapped_column(Integer)

    created_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())

    product: Mapped[Product] = relationship(lazy="selectin")

    __table_args__ = (
        UniqueConstraint("user_id", "product_id", name="uq_cart_items_user_product"),
        CheckConstraint("quantity > 0", name="ck_cart_items_quantity"),
    )

    @property
    def subtotal(self) -> Decimal:
        """Стоимость выбранного количества товара."""

        return self.product.price * self.quantity


@dataclass
class Cart:
    """Корзина с текущими ценами товаров."""

    items: list[CartItem]

    @property
    def total_quantity(self) -> int:
        """Общее количество товаров."""

        return sum(item.quantity for item in self.items)

    @property
    def total(self) -> Decimal:
        """Общая стоимость товаров."""

        return sum((item.subtotal for item in self.items), Decimal(0))
