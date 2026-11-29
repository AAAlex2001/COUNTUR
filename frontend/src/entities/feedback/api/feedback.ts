import { apiRequest, jsonBody } from "@/shared/api";
import type { FeedbackFields } from "../model/types";

/** Отправить обращение со страницы контактов. */
export const sendFeedback = async (fields: FeedbackFields): Promise<void> => {
  await apiRequest("/v1/feedback", jsonBody("POST", fields));
};
