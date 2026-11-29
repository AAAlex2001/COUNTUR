import type { ProductCardData, ProductList } from "@/entities/product";
import { apiRequest } from "@/shared/api";
import { getServerResponse } from "@/shared/api/server";

/** Собрать карточки со всех страниц избранного. */
async function readFavorites(request: (query: string) => Promise<Response>): Promise<ProductCardData[]> {
  const products: ProductCardData[] = [];

  while (true) {
    const response = await request(`?limit=200&offset=${products.length}`);
    const page: ProductList = await response.json();

    products.push(...page.products);
    if (products.length >= page.total || !page.products.length) return products;
  }
}

/** Прочитать избранное на сервере с cookie покупателя. */
export async function getFavorites(headers: HeadersInit): Promise<ProductCardData[] | null> {
  try {
    return await readFavorites((query) => getServerResponse(`/v1/favorites${query}`, headers));
  } catch {
    return null;
  }
}

/** Карточки избранного текущего покупателя. */
export const fetchFavorites = (signal?: AbortSignal) =>
  readFavorites((query) => apiRequest(`/v1/favorites${query}`, { signal }));

/** Добавить товар в избранное. */
export const addFavorite = (productId: number, signal?: AbortSignal) =>
  apiRequest(`/v1/favorites/${productId}`, { method: "PUT", signal });

/** Убрать товар из избранного. */
export const removeFavorite = (productId: number, signal?: AbortSignal) =>
  apiRequest(`/v1/favorites/${productId}`, { method: "DELETE", signal });
