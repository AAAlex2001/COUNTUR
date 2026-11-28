import type { ProductList } from "@/entities/product";
import { adminRequest } from "@/shared/api";
import { pageQuery } from "@/shared/api/pagination";

/** Загрузить избранные товары покупателя. */
export async function fetchUserFavorites(
  userId: number,
  limit: number,
  offset: number,
  signal?: AbortSignal,
): Promise<ProductList> {
  const query = pageQuery(limit, offset);
  const response = await adminRequest(`/users/${userId}/favorites?${query}`, { signal });
  return response.json();
}
