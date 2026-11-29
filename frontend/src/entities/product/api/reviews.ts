import { apiRequest } from "@/shared/api";
import type { ReviewList } from "../model/types";
import { REVIEWS_PER_PAGE } from "./products";

/** Страница отзывов товара, запрос из браузера. */
export const fetchProductReviews = async (slug: string, page: number): Promise<ReviewList> => {
  const offset = (page - 1) * REVIEWS_PER_PAGE;
  const response = await apiRequest(
    `/v1/products/${encodeURIComponent(slug)}/reviews?limit=${REVIEWS_PER_PAGE}&offset=${offset}`,
  );

  return response.json();
};
