from datetime import UTC, datetime

from app.core.mail import EmailClient
from app.core.mail_content import MailContent
from app.feedback.admin_repo import AdminFeedbackRepository
from app.feedback.admin_schemas import FeedbackReplySchema, FeedbackSchema
from app.feedback.exceptions import FeedbackNotFoundError
from app.feedback.models import FeedbackStatus


class ReplyFeedbackUseCase:
    """Ответ на обращение."""

    def __init__(self, messages: AdminFeedbackRepository, mail: EmailClient) -> None:
        """Подключить обращения и почту."""

        self.messages = messages
        self.mail = mail

    async def execute(self, message_id: int, payload: FeedbackReplySchema) -> FeedbackSchema:
        """Ответить покупателю."""

        message = await self.messages.lock_for_reply(message_id)
        if message is None:
            raise FeedbackNotFoundError(message_id)

        letter = MailContent(
            subject=f"Re: {message.subject}",
            heading="Ответ поддержки COUNTUR",
            body=payload.text,
        )
        await self.mail.send(message.email, letter)

        message.reply = payload.text
        message.status = FeedbackStatus.ANSWERED
        message.answered_at = datetime.now(UTC)

        message = await self.messages.save(message)

        return FeedbackSchema.model_validate(message)
