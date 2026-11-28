import { adminRequest, jsonBody } from "@/shared/api";
import type { FeedbackList, FeedbackMessage, StatusFilter } from "../model/types";

/** Страница обращений, свежие первыми. */
export const fetchFeedback = async (filter: StatusFilter, limit: number, offset: number): Promise<FeedbackList> => {
  const params = new URLSearchParams({ limit: String(limit), offset: String(offset) });

  if (filter !== "all") params.set("status", filter);

  const response = await adminRequest(`/feedback?${params}`);

  return response.json();
};

/** Обращение целиком вместе с ответом. */
export const fetchMessage = async (id: number): Promise<FeedbackMessage> => {
  const response = await adminRequest(`/feedback/${id}`);

  return response.json();
};

/** Удаляет обращение вместе с сохранённым ответом. */
export const deleteFeedbackMessage = async (id: number): Promise<void> => {
  await adminRequest(`/feedback/${id}`, { method: "DELETE" });
};

/** Ответить на обращение письмом на email отправителя. */
export const replyToMessage = async (id: number, text: string): Promise<FeedbackMessage> => {
  const response = await adminRequest(`/feedback/${id}/reply`, jsonBody("POST", { text }));

  return response.json();
};
