from app.support.keyboards import TOPICS, reply_keyboard
from app.support.messages import INSTRUCTIONS, DialogNotice
from app.support.request_form import RequestForm, Step
from app.support.usecases.forward_request import ForwardRequestUseCase
from telebot.types import ReplyKeyboardRemove

MAX_RETRIES = 3


def answer_matches(text: str, expected: str) -> bool:
    """Распознать ответ покупателя."""

    answer = expected.casefold()
    return text.casefold() in (answer, answer + ".", answer + "!")


class RequestDialog:
    """Диалог с покупателем."""

    def __init__(self, forward: ForwardRequestUseCase) -> None:
        """Подключить отправку заявок."""

        self.forward = forward
        self.forms: dict[int, RequestForm] = {}

    def start(self, chat_id: int) -> DialogNotice:
        """Предложить темы обращения."""

        self.forms.pop(chat_id, None)
        return DialogNotice(
            "Здравствуйте! Выберите тему вопроса:",
            reply_keyboard(TOPICS),
        )

    def receive(self, chat_id: int, text: str) -> DialogNotice | None:
        """Принять сообщение покупателя."""

        form = self.forms.get(chat_id)
        if form is None:
            return self.choose_topic(chat_id, text)

        if form.step == Step.RETRY:
            return self.retry(chat_id, form, text)

        if form.step == Step.ADDITION and answer_matches(text, "Нет"):
            return self.submit(chat_id, form)

        prompt = form.accept(text)
        if prompt:
            keyboard = reply_keyboard(["Нет"]) if form.step == Step.ADDITION else None
            return DialogNotice(prompt, keyboard)
        return None

    def choose_topic(self, chat_id: int, text: str) -> DialogNotice:
        """Начать заполнение заявки."""

        if text not in TOPICS:
            return DialogNotice(
                "Сначала выберите тему вопроса:",
                reply_keyboard(TOPICS),
            )

        self.forms[chat_id] = RequestForm(topic=text)
        return DialogNotice(INSTRUCTIONS, ReplyKeyboardRemove())

    def retry(self, chat_id: int, form: RequestForm, text: str) -> DialogNotice:
        """Повторить отправку заявки."""

        if not answer_matches(text, "Да"):
            return DialogNotice(
                "Для повторной отправки нажмите «Да».",
                reply_keyboard(["Да"]),
            )

        form.retries += 1
        return self.submit(chat_id, form)

    def submit(self, chat_id: int, form: RequestForm) -> DialogNotice:
        """Передать обращение владельцу."""

        if self.forward.execute(chat_id, form.summary()):
            return self.finish(
                chat_id, "Спасибо! Ваша заявка отправлена в службу поддержки."
            )

        if form.retries >= MAX_RETRIES:
            return self.finish(
                chat_id,
                "Не удалось отправить заявку после трёх повторных попыток. Заполните её позже.",
            )

        form.step = Step.RETRY
        return DialogNotice(
            "Не удалось отправить заявку. Нажмите «Да» для повтора.",
            reply_keyboard(["Да"]),
        )

    def finish(self, chat_id: int, notice: str) -> DialogNotice:
        """Завершить обращение покупателя."""

        del self.forms[chat_id]
        return DialogNotice(notice, reply_keyboard(TOPICS))
