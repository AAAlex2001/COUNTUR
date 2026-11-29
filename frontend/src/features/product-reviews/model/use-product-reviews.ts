"use client";

import { useReducer } from "react";
import { REVIEWS_PER_PAGE, fetchProductReviews, type ReviewList } from "@/entities/product";
import { errorMessage } from "@/shared/lib/errors";
import { useToast } from "@/shared/ui/toaster";
import { reviewsReducer } from "./reducer";

/** Отзывы товара с постраничной подгрузкой с сервера. */
export const useProductReviews = (slug: string, initial: ReviewList) => {
  const toast = useToast();
  const [state, dispatch] = useReducer(reviewsReducer, { list: initial, page: 1, pending: false });

  /** Загрузить и показать страницу отзывов. */
  const openPage = async (page: number) => {
    if (state.pending) return;

    dispatch({ type: "page/start" });

    try {
      const list = await fetchProductReviews(slug, page);
      dispatch({ type: "page/success", list, page });
    } catch (failure) {
      dispatch({ type: "page/error" });
      toast({ text: errorMessage(failure, "Не удалось загрузить отзывы"), tone: "error" });
    }
  };

  const pages = Math.ceil(state.list.total / REVIEWS_PER_PAGE);

  return { state, pages, openPage };
};
