export type FeedbackFields = {
  name: string;
  email: string;
  subject: string;
  message: string;
  consent: boolean;
};

export type FeedbackStatus = "new" | "answered";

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

export type FeedbackList = {
  messages: FeedbackMessage[];
  total: number;
};

export type StatusFilter = FeedbackStatus | "all";
