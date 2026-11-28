"use client";

import { useEffect, useState } from "react";
import { fetchUserFavorites } from "@/entities/favorite";
import type { ProductCardData } from "@/entities/product";
import { PAGE_SIZE, useUserPage } from "./use-user-page";

/** Загрузить избранное покупателя для админки. */
export function useUserFavorites(userId: number) {
  const [items, setItems] = useState<ProductCardData[]>([]);

  const { state, pages, openPage, dispatch } = useUserPage();
  const page = state.page;

  useEffect(() => {
    const controller = new AbortController();
    const offset = (page - 1) * PAGE_SIZE;

    fetchUserFavorites(userId, PAGE_SIZE, offset, controller.signal)
      .then((result) => {
        if (controller.signal.aborted) return;
        setItems(result.products);
        dispatch({ type: "loaded", total: result.total });
      })
      .catch(() => {
        if (!controller.signal.aborted) dispatch({ type: "failed" });
      });

    return () => controller.abort();
  }, [userId, page, dispatch]);

  return { state, pages, openPage, items };
}
