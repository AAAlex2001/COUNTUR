import type { AdminReview, AdminReviewList } from "@/entities/product";

export type ReviewFields = {
  author: string;
  rating: string;
  text: string;
};

export type ReviewsState = {
  list: AdminReviewList;
  page: number;
  loading: boolean;
  failed: boolean;
  pending: boolean;
  editingId: number | null;
  fields: ReviewFields;
  removingId: number | null;
};

export type ReviewsAction =
  | { type: "load/start"; page: number }
  | { type: "load/success"; list: AdminReviewList }
  | { type: "load/error" }
  | { type: "edit/open"; review: AdminReview }
  | { type: "edit/close" }
  | { type: "fields/change"; changes: Partial<ReviewFields> }
  | { type: "update/start" }
  | { type: "update/success"; review: AdminReview }
  | { type: "update/error" }
  | { type: "remove/ask"; id: number }
  | { type: "remove/cancel" }
  | { type: "remove/start" }
  | { type: "remove/success"; id: number }
  | { type: "remove/error" };
