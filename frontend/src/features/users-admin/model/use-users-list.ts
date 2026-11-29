"use client";

import { useEffect, useReducer } from "react";
import { fetchAdminUsers } from "@/entities/user";
import { INITIAL_USERS_LIST, usersListReducer } from "./reducer";

const PAGE_SIZE = 50;

/** Список покупателей админки: поиск и листание страниц. */
export const useUsersList = () => {
  const [state, dispatch] = useReducer(usersListReducer, INITIAL_USERS_LIST);
  const { query, page, loading, failed } = state;

  useEffect(() => {
    if (!loading) return;
    let active = true;

    fetchAdminUsers(query, PAGE_SIZE, (page - 1) * PAGE_SIZE)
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
