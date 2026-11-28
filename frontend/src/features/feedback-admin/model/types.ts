import type { FeedbackMessage, FeedbackList, StatusFilter } from "@/entities/feedback";

export type FeedbackQuery = {
  filter: StatusFilter;
  page: number;
};

export type ListState = {
  query: FeedbackQuery;
  list: FeedbackList | null;
  loading: boolean;
  failed: boolean;
};

export type ListAction =
  | { type: "load/start"; query: FeedbackQuery }
  | { type: "load/success"; list: FeedbackList }
  | { type: "load/error" };

export type MessageState = {
  message: FeedbackMessage | null;
  failed: boolean;
  reply: string;
  pending: boolean;
  showErrors: boolean;
};

export type MessageAction =
  | { type: "load/success"; message: FeedbackMessage }
  | { type: "load/error" }
  | { type: "reply/change"; reply: string }
  | { type: "errors/show" }
  | { type: "send/start" }
  | { type: "send/success"; message: FeedbackMessage; sentDraft: string }
  | { type: "send/error" };

export type DeleteFeedbackStatus = "idle" | "confirming" | "deleting";
