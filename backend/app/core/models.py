"""Все модели приложения в одном месте, чтобы их видели Alembic и SQLAlchemy."""

from app.auth.models import AuthSession
from app.cart.models import CartItem
from app.catalog.models import (
    Attribute,
    Brand,
    Category,
    Product,
    ProductImage,
    ProductSpec,
    Review,
)
from app.collections.models import Collection, collection_products
from app.contacts.models import ContactsSettings
from app.core.base import Base
from app.documents.models import Document
from app.favorites.models import Favorite
from app.feedback.models import FeedbackMessage
from app.landing.models import Hero, HeroContent, Promotion
from app.orders.models import Order, OrderItem, OrderMail
from app.stock_notifications.models import StockSubscription
from app.users.models import User

__all__ = [
    "Base",
    "AuthSession",
    "CartItem",
    "Attribute",
    "Brand",
    "Category",
    "Product",
    "ProductImage",
    "ProductSpec",
    "Review",
    "Collection",
    "collection_products",
    "ContactsSettings",
    "Document",
    "Favorite",
    "FeedbackMessage",
    "Hero",
    "HeroContent",
    "Promotion",
    "Order",
    "OrderItem",
    "OrderMail",
    "StockSubscription",
    "User",
]
