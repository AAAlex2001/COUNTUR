"use client";

import { useReducer } from "react";
import type { PageStatus } from "./types";

export const PAGE_SIZE = 10;

type PageAction =
  | { type: "open"; page: number }
  | { type: "loaded"; total: number }
  | { type: "failed" };

function pageReducer(state: PageStatus, action: PageAction): PageStatus {
  switch (action.type) {
    case "open":
      return { ...state, page: action.page, loading: true, failed: false };

    case "loaded":
      return { ...state, total: action.total, loading: false, failed: false };

    case "failed":
      return { ...state, loading: false, failed: true };
  }
}

/** Хранить номер страницы и результат её загрузки в админке. */
export function useUserPage() {
  const [state, dispatch] = useReducer(pageReducer, { page: 1, total: 0, loading: true, failed: false });
  const pages = Math.ceil(state.total / PAGE_SIZE);
  const openPage = (page: number) => dispatch({ type: "open", page });

  return { state, pages, openPage, dispatch };
}
