import type { ReviewsAction, ReviewsState } from "./types";

/** Обновляет страницу отзывов и открытую форму редактирования. */
export const reviewsReducer = (state: ReviewsState, action: ReviewsAction): ReviewsState => {
  switch (action.type) {
    case "load/start":
      return { ...state, loading: true, failedPage: null, removingId: null };

    case "load/finish":
      return { ...state, page: action.page, list: action.list, loading: false, pending: false };

    case "load/error":
      return { ...state, loading: false, failedPage: action.page, pending: false };

    case "request/start":
      return { ...state, pending: true };

    case "request/error":
      return { ...state, pending: false };

    case "review/removed":
      return {
        ...state,
        removingId: null,
        list: {
          reviews: state.list.reviews.filter((review) => review.id !== action.id),
          total: state.list.total - 1,
        },
      };

    case "review/updated":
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

    case "remove/ask":
      return { ...state, removingId: action.id };

    case "remove/cancel":
      return { ...state, removingId: null };

    default:
      return state;
  }
};
