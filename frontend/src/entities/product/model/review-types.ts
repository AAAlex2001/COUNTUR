import type { Review } from "./types";

/** Отзыв в админке, включая скрытые. */
export type AdminReview = Review & {
  is_published: boolean;
};

/** Страница отзывов товара в админке. */
export type AdminReviewList = {
  reviews: AdminReview[];
  total: number;
};

/** Изменения отзыва из админки. */
export type ReviewChanges = {
  author_name?: string;
  rating?: number;
  text?: string;
  is_published?: boolean;
};
