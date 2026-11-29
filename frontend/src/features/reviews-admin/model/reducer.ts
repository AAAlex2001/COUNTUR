import type { ReviewsAction, ReviewsState } from "./types";

export const INITIAL_REVIEWS: ReviewsState = {
  list: { reviews: [], total: 0 },
  page: 1,
  loading: true,
  failed: false,
  pending: false,
  editingId: null,
  fields: { author: "", rating: "5", text: "" },
  removingId: null,
};

/** Обновляет страницу отзывов, открытую форму правки и подтверждение удаления. */
export const reviewsReducer = (state: ReviewsState, action: ReviewsAction): ReviewsState => {
  switch (action.type) {
    case "load/start":
      return { ...state, page: action.page, loading: true, failed: false, removingId: null };

    case "load/success":
      return { ...state, list: action.list, loading: false, pending: false };

    case "load/error":
      return {
        ...state,
        list: { ...state.list, reviews: [] },
        loading: false,
        failed: true,
        pending: false,
      };

    case "edit/open":
      return {
        ...state,
        editingId: action.review.id,
        fields: {
          author: action.review.author_name,
          rating: String(action.review.rating),
          text: action.review.text,
        },
      };

    case "edit/close":
      return { ...state, editingId: null };

    case "fields/change":
      return { ...state, fields: { ...state.fields, ...action.changes } };

    case "update/start":
    case "remove/start":
      return { ...state, pending: true };

    case "update/success":
      return {
        ...state,
        pending: false,
        editingId: state.editingId === action.review.id ? null : state.editingId,
        list: {
          ...state.list,
          reviews: state.list.reviews.map((review) =>
            review.id === action.review.id ? action.review : review,
          ),
        },
      };

    case "update/error":
    case "remove/error":
      return { ...state, pending: false };

    case "remove/ask":
      return { ...state, removingId: action.id };

    case "remove/cancel":
      return { ...state, removingId: null };

    case "remove/success":
      return {
        ...state,
        removingId: null,
        list: {
          reviews: state.list.reviews.filter((review) => review.id !== action.id),
          total: state.list.total - 1,
        },
      };

    default:
      return state;
  }
};
