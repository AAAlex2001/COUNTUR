"use client";

import { useEffect, useState, type Dispatch } from "react";
import { fetchAdminReviews } from "@/entities/product";
import { errorMessage } from "@/shared/lib/errors";
import { useToast } from "@/shared/ui/toaster";
import type { ReviewsAction } from "./types";

export const PAGE_SIZE = 10;

/** Загрузить выбранную страницу отзывов. */
export function useReviewPage(productId: number, dispatch: Dispatch<ReviewsAction>) {
  const [request, setRequest] = useState({ page: 1 });
  const toast = useToast();

  useEffect(() => {
    const controller = new AbortController();
    const { page } = request;
    const offset = (page - 1) * PAGE_SIZE;

    fetchAdminReviews(productId, PAGE_SIZE, offset, controller.signal)
      .then((list) => {
        if (!controller.signal.aborted) dispatch({ type: "load/finish", list, page });
      })
      .catch((error) => {
        if (controller.signal.aborted) return;

        dispatch({ type: "load/error", page });
        toast({ text: errorMessage(error, "Не удалось загрузить отзывы"), tone: "error" });
      });

    return () => controller.abort();
  }, [productId, request, dispatch, toast]);

  return function openPage(page: number) {
    dispatch({ type: "load/start" });
    setRequest({ page });
  };
}
