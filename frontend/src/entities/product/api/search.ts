import { apiRequest } from "@/shared/api";
import type { ProductList } from "../model/types";

/** Поиск товаров по названию из браузера — для подсказок в шапке. */
export const searchProducts = async (query: string, limit: number, signal?: AbortSignal): Promise<ProductList> => {
  const params = new URLSearchParams({ q: query, limit: String(limit) });
  const response = await apiRequest(`/v1/products?${params}`, { signal });

  return response.json();
};
