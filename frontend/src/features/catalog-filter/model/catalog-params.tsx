"use client";

import { useRouter, useSearchParams } from "next/navigation";
import { createContext, useContext, useOptimistic, useTransition, type ReactNode } from "react";
import { CATALOG_PATH, paramPairs } from "@/entities/product";

type ParamChanges = { [name: string]: string | string[] | null };

type CatalogParamsValue = {
  searchParams: URLSearchParams;
  pending: boolean;
  update: (changes: ParamChanges) => void;
};

const CatalogParamsContext = createContext<CatalogParamsValue | null>(null);

type CatalogParamsProviderProps = {
  children: ReactNode;
};

/** Параметры каталога в адресе страницы: чтение, изменение и признак загрузки новой выдачи. */
export const CatalogParamsProvider = ({ children }: CatalogParamsProviderProps) => {
  const router = useRouter();
  const url = useSearchParams();
  const [searchParams, setParams] = useOptimistic<URLSearchParams>(url);
  const [pending, startTransition] = useTransition();

  /**
   * Открыть каталог с новыми значениями параметров. null убирает параметр.
   * Любое изменение, кроме самой страницы, возвращает на первую страницу.
   */
  const update = (changes: ParamChanges) => {
    const params = new URLSearchParams(searchParams.toString());

    params.delete("page");
    for (const name of Object.keys(changes)) params.delete(name);
    for (const [name, value] of paramPairs(changes)) params.append(name, value);

    startTransition(() => {
      setParams(params);
      router.push(params.size ? `${CATALOG_PATH}?${params}` : CATALOG_PATH, { scroll: "page" in changes });
    });
  };

  return (
    <CatalogParamsContext.Provider value={{ searchParams, pending, update }}>
      {children}
    </CatalogParamsContext.Provider>
  );
};

/** Параметры каталога из CatalogParamsProvider. */
export const useCatalogParams = (): CatalogParamsValue => {
  const value = useContext(CatalogParamsContext);

  if (!value) {
    throw new Error("useCatalogParams можно вызывать только внутри CatalogParamsProvider");
  }

  return value;
};
