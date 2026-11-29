import { adminRequest, jsonBody } from "@/shared/api";
import { pageQuery } from "@/shared/api/pagination";
import type { AdminReview, AdminReviewList, ReviewChanges } from "../model/review-types";

/** Страница отзывов товара, включая скрытые. */
export const fetchAdminReviews = async (
  productId: number,
  limit: number,
  offset: number,
  signal?: AbortSignal,
): Promise<AdminReviewList> => {
  const response = await adminRequest(`/products/${productId}/reviews?${pageQuery(limit, offset)}`, { signal });

  return response.json();
};

/** Изменить отзыв: автора, оценку, текст или показ на сайте. */
export const updateReview = async (id: number, changes: ReviewChanges): Promise<AdminReview> => {
  const response = await adminRequest(`/reviews/${id}`, jsonBody("PATCH", changes));

  return response.json();
};

/** Удалить отзыв. */
export const deleteReview = async (id: number): Promise<void> => {
  await adminRequest(`/reviews/${id}`, { method: "DELETE" });
};
