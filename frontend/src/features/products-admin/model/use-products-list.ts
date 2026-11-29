"use client";

import { useEffect, useReducer } from "react";
import { fetchAdminProducts } from "@/entities/product";
import { INITIAL_LIST, listReducer } from "./reducer";

const PAGE_SIZE = 50;

/** Список товаров админки: поиск и листание страниц. */
export const useProductsList = () => {
  const [state, dispatch] = useReducer(listReducer, INITIAL_LIST);
  const { query, page, loading, failed } = state;

  useEffect(() => {
    if (!loading) return;
    let active = true;

    fetchAdminProducts(query, PAGE_SIZE, (page - 1) * PAGE_SIZE)
      .then((list) => {
        if (active) dispatch({ type: "load/success", list });
      })
      .catch(() => {
        if (active) dispatch({ type: "load/error" });
      });

    return () => {
      active = false;
    };
  }, [query, page, loading]);

  const changeSearch = (value: string) => dispatch({ type: "search/change", value });

  /** Загрузить страницу списка с поисковым запросом. Ту же страницу загружает только после ошибки. */
  const open = (nextQuery: string, nextPage: number) => {
    const isSamePage = nextQuery === query && nextPage === page;
    if (isSamePage && !failed) return;

    dispatch({ type: "load/start", query: nextQuery, page: nextPage });
  };

  const submitSearch = () => open(state.search.trim(), 1);
  const openPage = (nextPage: number) => open(query, nextPage);

  const pages = Math.ceil((state.list?.total ?? 0) / PAGE_SIZE);

  return { state, pages, changeSearch, submitSearch, openPage };
};
