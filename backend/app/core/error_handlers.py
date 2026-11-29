"""Перевод доменных ошибок всех фич в HTTP-ответы `{"detail": ...}`."""

from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse

from app.admin.exceptions import InvalidCredentialsError as AdminLoginError
from app.auth.exceptions import AuthenticationRequiredError
from app.cart.exceptions import CartItemNotFoundError, NotEnoughStockError, ProductUnavailableError
from app.catalog.exceptions import (
    AttributeAlreadyExistsError,
    AttributeNotFoundError,
    BrandNotFoundError,
    CategoryInUseError,
    CategoryNotFoundError,
    ImageNotFoundError,
    InvalidFilterError,
    InvalidProductCategoryError,
    InvalidProductError,
    LastProductImageError,
    ProductNotFoundError,
    ReviewNotFoundError,
    SkuAlreadyTakenError,
)
from app.collections.exceptions import CollectionNotFoundError, UnknownProductError
from app.core.exceptions import MailDeliveryError, MailNotConfiguredError, UploadError
from app.delivery.exceptions import (
    CarrierUnavailableError,
    DeliveryNotConfiguredError,
    InvalidShipmentError,
)
from app.documents.exceptions import DocumentNotFoundError
from app.feedback.exceptions import FeedbackNotFoundError
from app.orders.exceptions import (
    EmptyCartError,
    InvalidPhoneError,
    OrderNotFoundError,
    OrderStatusError,
)
from app.stock_notifications.exceptions import ProductAlreadyAvailableError
from app.users.exceptions import (
    EmailAlreadyTakenError,
    InvalidCredentialsError,
    InvalidCurrentPasswordError,
    UserNotFoundError,
    WeakPasswordError,
)

ERROR_RESPONSES = {
    AdminLoginError: (401, "Неверный логин или пароль"),
    AuthenticationRequiredError: (401, "Требуется вход"),
    InvalidCredentialsError: (401, "Неверный email или пароль"),
    InvalidCurrentPasswordError: (403, "Неверный текущий пароль"),
    AttributeNotFoundError: (404, "Параметр не найден"),
    BrandNotFoundError: (404, "Бренд не найден"),
    CartItemNotFoundError: (404, "Товара нет в корзине"),
    CategoryNotFoundError: (404, "Категория не найдена"),
    CollectionNotFoundError: (404, "Подборка не найдена"),
    DocumentNotFoundError: (404, "Документ не найден"),
    FeedbackNotFoundError: (404, "Обращение не найдено"),
    ImageNotFoundError: (404, "Фото не найдено"),
    OrderNotFoundError: (404, "Заказ не найден"),
    ProductNotFoundError: (404, "Товар не найден"),
    ReviewNotFoundError: (404, "Отзыв не найден"),
    UserNotFoundError: (404, "Покупатель не найден"),
    AttributeAlreadyExistsError: (409, "В категории уже есть параметр с таким названием"),
    CategoryInUseError: (409, "В категории есть товары. Сначала перенесите или удалите их"),
    EmailAlreadyTakenError: (409, "На этот email уже есть аккаунт"),
    EmptyCartError: (409, "Корзина пуста"),
    LastProductImageError: (409, None),
    MailNotConfiguredError: (409, "Отправка писем не настроена: укажите SMTP в настройках сервера"),
    NotEnoughStockError: (409, None),
    OrderStatusError: (409, None),
    ProductAlreadyAvailableError: (409, "Товар уже в наличии"),
    ProductUnavailableError: (409, None),
    SkuAlreadyTakenError: (409, "Этот артикул уже занят другим товаром"),
    InvalidFilterError: (422, None),
    InvalidPhoneError: (422, None),
    InvalidProductCategoryError: (422, "Категория не найдена"),
    InvalidProductError: (422, None),
    InvalidShipmentError: (422, None),
    UnknownProductError: (422, None),
    UploadError: (422, None),
    WeakPasswordError: (422, None),
    CarrierUnavailableError: (502, None),
    MailDeliveryError: (502, None),
    DeliveryNotConfiguredError: (503, None),
}


async def error_response(request: Request, error: Exception) -> JSONResponse:
    """Ответить кодом и текстом из ERROR_RESPONSES; без текста — сообщением самой ошибки."""

    status, detail = ERROR_RESPONSES[type(error)]
    if detail is None:
        detail = str(error)

    return JSONResponse({"detail": detail}, status_code=status)


def register_error_handlers(app: FastAPI) -> None:
    """Подключить обработчик к каждой ошибке из ERROR_RESPONSES."""

    for error in ERROR_RESPONSES:
        app.add_exception_handler(error, error_response)
