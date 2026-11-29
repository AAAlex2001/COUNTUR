"use client";

import { useEffect, useReducer } from "react";
import { deleteReview, fetchAdminReviews } from "@/entities/product";
import { errorMessage } from "@/shared/lib/errors";
import { useToast } from "@/shared/ui/toaster";
import { INITIAL_REVIEWS, reviewsReducer } from "./reducer";
import { useReviewEditor } from "./use-review-editor";

const PAGE_SIZE = 10;

/** Отзывы товара в админке: листание, правка, показ на сайте и удаление. */
export const useAdminReviews = (productId: number) => {
  const toast = useToast();
  const [state, dispatch] = useReducer(reviewsReducer, INITIAL_REVIEWS);
  const { page, loading } = state;

  useEffect(() => {
    if (!loading) return;
    const controller = new AbortController();

    fetchAdminReviews(productId, PAGE_SIZE, (page - 1) * PAGE_SIZE, controller.signal)
      .then((list) => {
        if (!controller.signal.aborted) dispatch({ type: "load/success", list });
      })
      .catch(() => {
        if (!controller.signal.aborted) dispatch({ type: "load/error" });
      });

    return () => controller.abort();
  }, [productId, page, loading]);

  /** Загрузить страницу отзывов. Та же страница загружается заново — так работает и повтор после ошибки. */
  const openPage = (nextPage: number) => dispatch({ type: "load/start", page: nextPage });

  const editor = useReviewEditor(state, dispatch);

  const askRemove = (id: number) => dispatch({ type: "remove/ask", id });
  const cancelRemove = () => dispatch({ type: "remove/cancel" });

  /** Удалить отзыв, для которого открыто подтверждение, и перечитать страницу. */
  const remove = async () => {
    if (state.removingId === null || state.pending) return;

    const lastOnPage = state.list.reviews.length === 1 && page > 1;

    dispatch({ type: "remove/start" });

    try {
      await deleteReview(state.removingId);
      dispatch({ type: "remove/success", id: state.removingId });
      toast({ text: "Отзыв удалён" });
      openPage(lastOnPage ? page - 1 : page);
    } catch (failure) {
      dispatch({ type: "remove/error" });
      toast({ text: errorMessage(failure, "Не удалось удалить отзыв"), tone: "error" });
    }
  };

  const pages = Math.ceil(state.list.total / PAGE_SIZE);

  return { state, pages, openPage, editor, askRemove, cancelRemove, remove };
};
