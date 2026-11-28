import type { Review } from "./types";

export type AdminReview = Review & {
  is_published: boolean;
};

export type AdminReviewList = {
  reviews: AdminReview[];
  total: number;
};

export type ReviewChanges = {
  author_name?: string;
  rating?: number;
  text?: string;
  is_published?: boolean;
};
