"""Ошибки поддержки."""

class ReplyStorageError(Exception):
    """Ошибка доступа к адресатам ответов поддержки."""


class FormCompletedError(Exception):
    """Заявка уже заполнена, новых ответов она не принимает."""
