"use client";

import { useEffect, useState } from "react";
import { useCatalogParams } from "./catalog-params";

const DEBOUNCE_MS = 400;
const MIN_QUERY_LENGTH = 2;

/** Синхронизировать строку поиска с адресом после паузы или по Enter. */
export function useCatalogSearch() {
  const { searchParams, update } = useCatalogParams();
  const query = searchParams.get("q") ?? "";
  const [draft, setDraft] = useState<{ query: string; text: string } | null>(null);

  if (draft && draft.query !== query) setDraft(null);

  const value = draft?.text ?? query;

  const text = value.trim();
  const search = text.length >= MIN_QUERY_LENGTH ? text : "";

  useEffect(() => {
    if (!draft || search === query) return;

    const timer = setTimeout(() => update({ q: search || null }), DEBOUNCE_MS);
    return () => clearTimeout(timer);
  }, [draft, query, search, update]);

  /** Применить поиск сразу при нажатии Enter. */
  function apply() {
    if (search !== query) update({ q: search || null });
  }

  /** Сохранить набираемый текст до применения поиска. */
  function change(text: string) {
    setDraft({ query, text });
  }

  return { value, change, apply };
}
