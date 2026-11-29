"""Диалог покупателя: выбор темы и заполнение заявки."""

from app.support.keyboards import BACK, NEW_REQUEST, TOPICS, form_keyboard, reply_keyboard
from app.support.messages import DialogNotice, request_instructions
from app.support.request_form import STEP_PROMPTS, RequestForm, Step
from app.support.usecases.forward_request import ForwardRequestUseCase
from telebot.types import ReplyKeyboardMarkup

MAX_RETRIES = 3


def answer_matches(text: str, expected: str) -> bool:
    """Распознать ответ покупателя."""

    answer = expected.casefold()
    return text.casefold() in (answer, answer + ".", answer + "!")


def step_keyboard(form: RequestForm) -> ReplyKeyboardMarkup:
    """Кнопки для текущего шага заявки."""

    if form.step == Step.ADDITION:
        return form_keyboard(["Нет"])
    if form.step == Step.RETRY:
        return form_keyboard(["Да"])
    return form_keyboard([])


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

    def receive(self, chat_id: int, text: str) -> DialogNotice:
        """Принять сообщение покупателя."""

        if answer_matches(text, NEW_REQUEST):
            return self.start(chat_id)

        form = self.forms.get(chat_id)
        if form is None:
            return self.choose_topic(chat_id, text)

        if answer_matches(text, BACK):
            return self.back(chat_id, form)

        if form.step == Step.RETRY:
            return self.retry(chat_id, form, text)

        if form.step == Step.ADDITION and answer_matches(text, "Нет"):
            return self.submit(chat_id, form)

        prompt = form.accept(text)
        return DialogNotice(prompt, step_keyboard(form))

    def choose_topic(self, chat_id: int, text: str) -> DialogNotice:
        """Начать заполнение заявки."""

        if text not in TOPICS:
            return DialogNotice(
                "Сначала выберите тему вопроса:",
                reply_keyboard(TOPICS),
            )

        form = RequestForm(topic=text)
        self.forms[chat_id] = form
        return DialogNotice(
            STEP_PROMPTS[form.step],
            step_keyboard(form),
            intro=request_instructions(text),
        )

    def back(self, chat_id: int, form: RequestForm) -> DialogNotice:
        """Вернуться на шаг назад. С первого шага — к выбору темы."""

        if form.step == Step.NAME:
            return self.start(chat_id)

        prompt = form.go_back()
        return DialogNotice(prompt, step_keyboard(form))

    def retry(self, chat_id: int, form: RequestForm, text: str) -> DialogNotice:
        """Повторить отправку заявки."""

        if not answer_matches(text, "Да"):
            return DialogNotice("Для повторной отправки нажмите «Да».", step_keyboard(form))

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
            step_keyboard(form),
        )

    def finish(self, chat_id: int, notice: str) -> DialogNotice:
        """Завершить обращение покупателя."""

        del self.forms[chat_id]
        return DialogNotice(notice, reply_keyboard(TOPICS))
