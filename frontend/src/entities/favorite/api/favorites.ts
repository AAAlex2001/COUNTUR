import type { ProductCardData, ProductList } from "@/entities/product";
import { API_URL, readErrorMessage } from "@/shared/api";
import { internalFetch } from "@/shared/api/server";

/** Запрос к API избранного. */
const requestFavorites = async (path: string, method: string, signal?: AbortSignal): Promise<Response> => {
  const response = await fetch(`${API_URL}/v1/favorites${path}`, {
    method,
    signal,
    credentials: "include",
  });

  if (!response.ok) throw new Error(await readErrorMessage(response));

  return response;
};

/** Собрать карточки со всех страниц избранного. */
async function readFavorites(request: (query: string) => Promise<Response>): Promise<ProductCardData[]> {
  const products: ProductCardData[] = [];

  while (true) {
    const response = await request(`?limit=200&offset=${products.length}`);
    if (!response.ok) throw new Error(await readErrorMessage(response));

    const page: ProductList = await response.json();
    products.push(...page.products);
    if (products.length >= page.total || !page.products.length) return products;
  }
}

/** Прочитать избранное на сервере с cookie покупателя. */
export async function getFavorites(headers: HeadersInit): Promise<ProductCardData[] | null> {
  try {
    return await readFavorites((query) => internalFetch(`/v1/favorites${query}`, { cache: "no-store", headers }));
  } catch {
    return null;
  }
}

/** Карточки избранного текущего покупателя. */
export const fetchFavorites = (signal?: AbortSignal) =>
  readFavorites((query) => fetch(`${API_URL}/v1/favorites${query}`, { credentials: "include", signal }));

/** Добавить товар в избранное. */
export const addFavorite = (productId: number, signal?: AbortSignal) => requestFavorites(`/${productId}`, "PUT", signal);

/** Убрать товар из избранного. */
export const removeFavorite = (productId: number, signal?: AbortSignal) => requestFavorites(`/${productId}`, "DELETE", signal);
