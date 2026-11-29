"use client";

import { useRouter } from "next/navigation";
import { useEffect, useState } from "react";
import { productPath, searchProducts, type ProductCardData } from "@/entities/product";
import { errorMessage } from "@/shared/lib/errors";
import { useToast } from "@/shared/ui/toaster";

const DEBOUNCE_MS = 250;
const MIN_QUERY_LENGTH = 2;
const SUGGESTIONS_LIMIT = 6;

/** Найденные товары и строка, по которой их искали. */
type SearchResult = {
  query: string;
  products: ProductCardData[];
};

/** Найти товары для подсказок в шапке и открыть первый по Enter. */
export const useProductSearch = () => {
  const router = useRouter();
  const toast = useToast();
  const [query, setQuery] = useState("");
  const [open, setOpen] = useState(false);
  const [result, setResult] = useState<SearchResult | null>(null);

  const search = query.trim();
  const matches = result?.query === search ? result.products : null;
  const visible = open && search.length >= MIN_QUERY_LENGTH;
  const loading = visible && matches === null;

  useEffect(() => {
    if (!loading) return;

    const request = new AbortController();

    /** Запросить первые товары по строке поиска. */
    const load = async () => {
      try {
        const list = await searchProducts(search, SUGGESTIONS_LIMIT, request.signal);
        if (!request.signal.aborted) setResult({ query: search, products: list.products });
      } catch (error) {
        if (request.signal.aborted) return;
        setOpen(false);
        toast({ text: errorMessage(error, "Не удалось найти товары"), tone: "error" });
      }
    };

    const timer = setTimeout(load, DEBOUNCE_MS);
    return () => {
      clearTimeout(timer);
      request.abort();
    };
  }, [search, loading, toast]);

  /** Изменить строку поиска и показать подсказки. */
  const change = (text: string) => {
    setQuery(text);
    setOpen(true);
  };

  /** Показать подсказки, когда поле получило фокус. */
  const show = () => setOpen(true);

  /** Скрыть подсказки. */
  const hide = () => setOpen(false);

  /** Открыть первый найденный товар по Enter. */
  const submit = () => {
    const first = matches?.[0];
    if (!first) return;

    setOpen(false);
    router.push(productPath(first.slug));
  };

  return {
    query,
    products: matches ?? [],
    loading,
    visible,
    change,
    show,
    hide,
    submit,
  };
};
