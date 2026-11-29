"use client";

import { useEffect, useReducer } from "react";
import { fetchFeedback, type StatusFilter } from "@/entities/feedback";
import { INITIAL_LIST, listReducer } from "./reducer";
import type { FeedbackQuery } from "./types";

const PAGE_SIZE = 20;

/** Список обращений админки: фильтр по статусу и листание страниц. */
export const useFeedbackList = () => {
  const [state, dispatch] = useReducer(listReducer, INITIAL_LIST);
  const { query, failed } = state;

  useEffect(() => {
    let active = true;

    fetchFeedback(query.filter, PAGE_SIZE, (query.page - 1) * PAGE_SIZE)
      .then((list) => {
        if (active) dispatch({ type: "load/success", list });
      })
      .catch(() => {
        if (active) dispatch({ type: "load/error" });
      });

    return () => {
      active = false;
    };
  }, [query]);

  /** Загрузить страницу с фильтром. Ту же страницу загружает только после ошибки. */
  const open = (nextQuery: FeedbackQuery) => {
    const isSamePage = nextQuery.filter === query.filter && nextQuery.page === query.page;
    if (isSamePage && !failed) return;

    dispatch({ type: "load/start", query: nextQuery });
  };

  const changeFilter = (filter: StatusFilter) => open({ filter, page: 1 });
  const openPage = (page: number) => open({ ...query, page });

  const pages = Math.ceil((state.list?.total ?? 0) / PAGE_SIZE);

  return { state, pages, changeFilter, openPage };
};
