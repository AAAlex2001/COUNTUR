"use client";

import { useEffect, useReducer } from "react";
import { fetchFeedback, type StatusFilter } from "@/entities/feedback";
import { listReducer } from "./reducers";

const PAGE_SIZE = 20;

/** Список обращений админки: фильтр по статусу и листание страниц. */
export const useFeedbackList = () => {
  const [state, dispatch] = useReducer(listReducer, {
    query: { filter: "new", page: 1 },
    list: null,
    loading: true,
    failed: false,
  });
  const { query } = state;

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

  const changeFilter = (filter: StatusFilter) => dispatch({ type: "load/start", query: { filter, page: 1 } });
  const openPage = (page: number) => dispatch({ type: "load/start", query: { ...query, page } });

  const pages = Math.ceil((state.list?.total ?? 0) / PAGE_SIZE);

  return { state, pages, changeFilter, openPage };
};
