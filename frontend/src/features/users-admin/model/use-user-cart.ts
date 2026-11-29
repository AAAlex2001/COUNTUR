"use client";

import { useEffect, useReducer, useState } from "react";
import { fetchUserCart, type CartItem } from "@/entities/cart";
import { INITIAL_PAGE, pageReducer } from "./reducer";

const PAGE_SIZE = 10;

/** Корзина покупателя в админке: страница позиций и листание. */
export const useUserCart = (userId: number) => {
  const [items, setItems] = useState<CartItem[]>([]);
  const [state, dispatch] = useReducer(pageReducer, INITIAL_PAGE);
  const { page, loading } = state;

  useEffect(() => {
    if (!loading) return;
    const controller = new AbortController();

    fetchUserCart(userId, PAGE_SIZE, (page - 1) * PAGE_SIZE, controller.signal)
      .then((result) => {
        if (controller.signal.aborted) return;
        setItems(result.items);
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
