"""Ошибки общей инфраструктуры. В HTTP-коды их переводит core/error_handlers.py."""


class MailDeliveryError(RuntimeError):
    """Ошибка доставки письма."""


class MailNotConfiguredError(RuntimeError):
    """Отсутствуют настройки почты."""


class UploadError(ValueError):
    """Файл не подходит: это не картинка или превышен размер."""
