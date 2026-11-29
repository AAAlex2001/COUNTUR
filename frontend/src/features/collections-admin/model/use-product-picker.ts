"use client";

import { useEffect, useReducer } from "react";
import { type ProductCardData, searchAdminProducts } from "@/entities/product";
import { INITIAL_PICKER, pickerReducer } from "./reducer";

const DEBOUNCE_MS = 250;

/** Поиск товаров для состава подборки: подсказки по мере ввода. */
export const useProductPicker = (onPick: (product: ProductCardData) => void) => {
  const [state, dispatch] = useReducer(pickerReducer, INITIAL_PICKER);
  const query = state.query.trim();
  const { loading } = state;

  useEffect(() => {
    if (!query || !loading) return;

    let active = true;
    const timer = setTimeout(() => {
      searchAdminProducts(query)
        .then((results) => {
          if (active) dispatch({ type: "search/success", results });
        })
        .catch(() => {
          if (active) dispatch({ type: "search/error" });
        });
    }, DEBOUNCE_MS);

    return () => {
      active = false;
      clearTimeout(timer);
    };
  }, [query, loading]);

  /** Изменить текст поиска. Новый запрос сбрасывает найденное и ищет заново, пустой — просто очищает. */
  const change = (value: string) => {
    const nextQuery = value.trim();

    if (nextQuery === query) {
      dispatch({ type: "search/change", query: value });
      return;
    }

    if (!nextQuery) {
      dispatch({ type: "search/reset", query: value });
      return;
    }

    dispatch({ type: "search/start", query: value });
  };

  const retry = () => dispatch({ type: "search/retry" });

  /** Добавить товар в состав и очистить поиск. */
  const pick = (product: ProductCardData) => {
    onPick(product);
    dispatch({ type: "search/reset", query: "" });
  };

  return { state, visible: query.length > 0, change, pick, retry };
};
