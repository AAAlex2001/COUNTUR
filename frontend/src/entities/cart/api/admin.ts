import { adminRequest } from "@/shared/api";
import { pageQuery } from "@/shared/api/pagination";
import type { CartPage } from "../model/types";

/** Загрузить позиции корзины покупателя. */
export async function fetchUserCart(
  userId: number,
  limit: number,
  offset: number,
  signal?: AbortSignal,
): Promise<CartPage> {
  const query = pageQuery(limit, offset);
  const response = await adminRequest(`/users/${userId}/cart?${query}`, { signal });
  return response.json();
}
