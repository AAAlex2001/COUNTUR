class GetHealthUseCase:
    """Проверка доступности API."""

    def execute(self) -> dict[str, str]:
        """Сообщить, что приложение принимает запросы."""

        return {"status": "ok"}
