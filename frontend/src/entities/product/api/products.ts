import { getServerResponse } from "@/shared/api/server";
import type { Product, ReviewList } from "../model/types";

/** Сколько отзывов показывать на одной странице. */
export const REVIEWS_PER_PAGE = 10;

const EMPTY_REVIEWS: ReviewList = { reviews: [], total: 0 };

/** Товар по slug. null, если товара нет или бэкенд недоступен. */
export const getProduct = async (slug: string): Promise<Product | null> => {
  try {
    const response = await getServerResponse(`/v1/products/${encodeURIComponent(slug)}`);

    return await response.json();
  } catch {
    return null;
  }
};

/** Первая страница отзывов товара. */
export const getProductReviews = async (slug: string): Promise<ReviewList> => {
  try {
    const response = await getServerResponse(`/v1/products/${encodeURIComponent(slug)}/reviews?limit=${REVIEWS_PER_PAGE}`);

    return await response.json();
  } catch {
    return EMPTY_REVIEWS;
  }
};
