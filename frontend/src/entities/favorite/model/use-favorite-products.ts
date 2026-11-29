"use client";

import { useEffect, useState } from "react";
import type { ProductCardData } from "@/entities/product";
import { fetchFavorites } from "../api/favorites";

/** Прочитать избранное и обновлять его после действий покупателя. */
export function useFavoriteProducts(signedIn: boolean, session: AbortSignal, initialProducts: ProductCardData[] | null) {
  const [owner, setOwner] = useState(session);
  const [products, setProducts] = useState<ProductCardData[]>(signedIn && initialProducts ? initialProducts : []);
  const [loading, setLoading] = useState(signedIn && initialProducts === null);
  const [error, setError] = useState(false);

  // Сменился аккаунт: избранное прежнего покупателя забываем и читаем заново.
  if (owner !== session) {
    setOwner(session);
    setProducts([]);
    setLoading(signedIn);
    setError(false);
  }

  useEffect(() => {
    if (!loading) return;
    const controller = new AbortController();

    fetchFavorites(controller.signal)
      .then((result) => {
        if (!controller.signal.aborted && !session.aborted) setProducts(result);
      })
      .catch(() => {
        if (!controller.signal.aborted && !session.aborted) setError(true);
      })
      .finally(() => {
        if (!controller.signal.aborted && !session.aborted) setLoading(false);
      });

    return () => controller.abort();
  }, [loading, session]);

  /** Обновить товар после сохранения выбора. */
  function updateProduct(product: ProductCardData, active: boolean) {
    setProducts((current) => {
      const remaining = current.filter((item) => item.id !== product.id);
      return active ? [product, ...remaining] : remaining;
    });
  }

  /** Перечитать избранное после ошибки загрузки. */
  function reload() {
    setError(false);
    setLoading(true);
  }

  return { products, loaded: !loading, error, updateProduct, reload };
}
