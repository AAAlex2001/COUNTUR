/** Поля формы обратной связи. */
export type FeedbackFields = {
  name: string;
  email: string;
  subject: string;
  message: string;
  consent: boolean;
};

/** Обращение ждёт ответа или уже отвечено. */
export type FeedbackStatus = "new" | "answered";

/** Обращение покупателя в админке. */
export type FeedbackMessage = {
  id: number;
  name: string;
  email: string;
  subject: string;
  message: string;
  status: FeedbackStatus;
  reply: string | null;
  answered_at: string | null;
  created_at: string;
};

/** Страница обращений. */
export type FeedbackList = {
  messages: FeedbackMessage[];
  total: number;
};

/** Фильтр списка обращений по статусу. */
export type StatusFilter = FeedbackStatus | "all";
