"use client";

import { useEffect, useReducer, useState } from "react";
import { fetchUserFavorites } from "@/entities/favorite";
import type { ProductCardData } from "@/entities/product";
import { INITIAL_PAGE, pageReducer } from "./reducer";

const PAGE_SIZE = 10;

/** Избранное покупателя в админке: страница товаров и листание. */
export const useUserFavorites = (userId: number) => {
  const [items, setItems] = useState<ProductCardData[]>([]);
  const [state, dispatch] = useReducer(pageReducer, INITIAL_PAGE);
  const { page, loading } = state;

  useEffect(() => {
    if (!loading) return;
    const controller = new AbortController();

    fetchUserFavorites(userId, PAGE_SIZE, (page - 1) * PAGE_SIZE, controller.signal)
      .then((result) => {
        if (controller.signal.aborted) return;
        setItems(result.products);
        dispatch({ type: "load/success", total: result.total });
      })
      .catch(() => {
        if (!controller.signal.aborted) dispatch({ type: "load/error" });
      });

    return () => controller.abort();
  }, [userId, page, loading]);

  const openPage = (nextPage: number) => dispatch({ type: "load/start", page: nextPage });
  const pages = Math.ceil(state.total / PAGE_SIZE);

  return { state, pages, openPage, items };
};
