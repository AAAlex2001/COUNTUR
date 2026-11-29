import type { FeedbackFields } from "@/entities/feedback";

export type FeedbackState = {
  fields: FeedbackFields;
  pending: boolean;
  sent: boolean;
};

export type FeedbackAction =
  | { type: "fields/change"; changes: Partial<FeedbackFields> }
  | { type: "send/start" }
  | { type: "send/success" }
  | { type: "send/error" }
  | { type: "form/reset" };
