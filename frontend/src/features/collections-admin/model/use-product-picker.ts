"use client";

import { useEffect, useReducer } from "react";
import { type ProductCardData, searchAdminProducts } from "@/entities/product";
import { pickerReducer } from "./reducers";

const DEBOUNCE_MS = 250;

/** Поиск товаров для состава подборки: подсказки по мере ввода. */
export const useProductPicker = (onPick: (product: ProductCardData) => void) => {
  const [state, dispatch] = useReducer(pickerReducer, { query: "", results: [], loading: false, failed: false });
  const query = state.query.trim();
  const { loading } = state;

  useEffect(() => {
    if (!query || !loading) return;

    let active = true;
    const timer = setTimeout(() => {
      searchAdminProducts(query)
        .then((results) => {
          if (active) dispatch({ type: "results/finish", results });
        })
        .catch(() => {
          if (active) dispatch({ type: "results/error" });
        });
    }, DEBOUNCE_MS);

    return () => {
      active = false;
      clearTimeout(timer);
    };
  }, [query, loading]);

  const change = (value: string) => dispatch({ type: "query/change", query: value });
  const retry = () => dispatch({ type: "results/retry" });

  /** Добавить товар в состав и очистить поиск. */
  const pick = (product: ProductCardData) => {
    onPick(product);
    dispatch({ type: "clear" });
  };

  return { state, visible: query.length > 0, change, pick, retry };
};
