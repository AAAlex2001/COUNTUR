"use client";

import { useReducer } from "react";
import { deleteReview } from "@/entities/product";
import { errorMessage } from "@/shared/lib/errors";
import { useToast } from "@/shared/ui/toaster";
import { PAGE_SIZE, useReviewPage } from "./use-review-page";
import { reviewsReducer } from "./reducer";
import { useReviewEditor } from "./use-review-editor";

/** Отзывы товара в админке: листание, правка, показ на сайте и удаление. */
export const useAdminReviews = (productId: number) => {
  const toast = useToast();
  const [state, dispatch] = useReducer(reviewsReducer, {
    list: { reviews: [], total: 0 },
    page: 1,
    loading: true,
    failedPage: null,
    pending: false,
    editingId: null,
    fields: { author: "", rating: "5", text: "" },
    removingId: null,
  });

  const openPage = useReviewPage(productId, dispatch);

  const editor = useReviewEditor(state.editingId, state.fields, dispatch);

  const askRemove = (id: number) => dispatch({ type: "remove/ask", id });
  const cancelRemove = () => dispatch({ type: "remove/cancel" });

  /** Удалить отзыв, для которого открыто подтверждение, и перечитать страницу. */
  const remove = async () => {
    if (state.removingId === null) return;

    const lastOnPage = state.list.reviews.length === 1 && state.page > 1;

    dispatch({ type: "request/start" });

    try {
      await deleteReview(state.removingId);
      dispatch({ type: "review/removed", id: state.removingId });
      toast({ text: "Отзыв удалён" });
      openPage(lastOnPage ? state.page - 1 : state.page);
    } catch (failure) {
      dispatch({ type: "request/error" });
      toast({ text: errorMessage(failure, "Не удалось удалить отзыв"), tone: "error" });
    }
  };

  const pages = Math.ceil(state.list.total / PAGE_SIZE);

  return { state, pages, openPage, editor, askRemove, cancelRemove, remove };
};
