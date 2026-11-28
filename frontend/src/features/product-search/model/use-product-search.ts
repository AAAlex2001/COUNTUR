"use client";

import { useRouter } from "next/navigation";
import { useEffect, useState } from "react";
import { productPath, searchProducts, type ProductCardData } from "@/entities/product";
import { errorMessage } from "@/shared/lib/errors";
import { useToast } from "@/shared/ui/toaster";

type SearchResult = {
  query: string;
  products: ProductCardData[];
};

/** Найти товары для подсказок в шапке и открыть первый по Enter. */
export function useProductSearch() {
  const router = useRouter();
  const toast = useToast();
  const [query, setQuery] = useState("");
  const [open, setOpen] = useState(false);
  const [result, setResult] = useState<SearchResult | null>(null);

  const search = query.trim();
  const matches = result?.query === search ? result.products : null;
  const visible = open && search.length >= 2;
  const loading = visible && matches === null;

  useEffect(() => {
    if (!loading) return;
    const request = new AbortController();

    async function load() {
      try {
        const list = await searchProducts(search, 6, request.signal);
        if (!request.signal.aborted) setResult({ query: search, products: list.products });
      } catch (error) {
        if (request.signal.aborted) return;
        setOpen(false);
        toast({ text: errorMessage(error, "Не удалось найти товары"), tone: "error" });
      }
    }

    const timer = setTimeout(load, 250);
    return () => {
      clearTimeout(timer);
      request.abort();
    };
  }, [search, loading, toast]);

  function change(text: string) {
    setQuery(text);
    setOpen(true);
  }

  function submit() {
    const first = matches?.[0];
    if (!first) return;

    setOpen(false);
    router.push(productPath(first.slug));
  }

  return {
    query,
    products: matches ?? [],
    loading,
    visible,
    change,
    open: () => setOpen(true),
    close: () => setOpen(false),
    submit,
  };
}
