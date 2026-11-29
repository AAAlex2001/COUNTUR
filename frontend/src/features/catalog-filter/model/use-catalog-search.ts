"use client";

import { useEffect, useState } from "react";
import { useCatalogParams } from "./catalog-params";

const DEBOUNCE_MS = 400;
const MIN_QUERY_LENGTH = 2;

/** Набранный текст и строка поиска из адреса, при которой его начали набирать. */
type Draft = {
  query: string;
  text: string;
};

/** Синхронизировать строку поиска с адресом после паузы или по Enter. */
export const useCatalogSearch = () => {
  const { searchParams, update } = useCatalogParams();
  const query = searchParams.get("q") ?? "";
  const [draft, setDraft] = useState<Draft | null>(null);

  // Поиск в адресе сменился (применили или сбросили фильтры) — черновик больше не нужен.
  if (draft && draft.query !== query) setDraft(null);

  const value = draft ? draft.text : query;
  const trimmed = value.trim();
  const search = trimmed.length >= MIN_QUERY_LENGTH ? trimmed : "";

  useEffect(() => {
    if (!draft || search === query) return;

    const timer = setTimeout(() => update({ q: search || null }), DEBOUNCE_MS);
    return () => clearTimeout(timer);
  }, [draft, query, search, update]);

  /** Сохранить набираемый текст до применения поиска. */
  const change = (text: string) => setDraft({ query, text });

  /** Применить поиск сразу при нажатии Enter. */
  const apply = () => {
    if (search !== query) update({ q: search || null });
  };

  return { value, change, apply };
};
