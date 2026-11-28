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
  failedPage: number | null;
  pending: boolean;
  editingId: number | null;
  fields: ReviewFields;
  removingId: number | null;
};

export type ReviewsAction =
  | { type: "load/start" }
  | { type: "load/error"; page: number }
  | { type: "load/finish"; page: number; list: AdminReviewList }
  | { type: "request/start" }
  | { type: "request/error" }
  | { type: "review/updated"; review: AdminReview }
  | { type: "review/removed"; id: number }
  | { type: "edit/open"; review: AdminReview }
  | { type: "edit/close" }
  | { type: "fields/change"; changes: Partial<ReviewFields> }
  | { type: "remove/ask"; id: number }
  | { type: "remove/cancel" };
