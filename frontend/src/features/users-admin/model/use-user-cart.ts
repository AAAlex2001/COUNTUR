"use client";

import { useEffect, useState } from "react";
import { fetchUserCart, type CartItem } from "@/entities/cart";
import { PAGE_SIZE, useUserPage } from "./use-user-page";

/** Загрузить корзину покупателя для админки. */
export function useUserCart(userId: number) {
  const [items, setItems] = useState<CartItem[]>([]);

  const { state, pages, openPage, dispatch } = useUserPage();
  const page = state.page;

  useEffect(() => {
    const controller = new AbortController();
    const offset = (page - 1) * PAGE_SIZE;

    fetchUserCart(userId, PAGE_SIZE, offset, controller.signal)
      .then((result) => {
        if (controller.signal.aborted) return;
        setItems(result.items);
        dispatch({ type: "loaded", total: result.total });
      })
      .catch(() => {
        if (!controller.signal.aborted) dispatch({ type: "failed" });
      });

    return () => controller.abort();
  }, [userId, page, dispatch]);

  return { state, pages, openPage, items };
}
