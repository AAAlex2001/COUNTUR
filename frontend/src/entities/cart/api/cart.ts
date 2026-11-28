import { API_URL, readErrorMessage } from "@/shared/api";
import { getServerResponse } from "@/shared/api/server";
import type { Cart } from "../model/types";

const JSON_HEADERS = { "Content-Type": "application/json" };

/** Корзина покупателя, запрос с сервера Next.js с его cookie. */
export const getCart = async (headers: HeadersInit): Promise<Cart | null> => {
  try {
    const response = await getServerResponse("/v1/cart", headers);

    return await response.json();
  } catch {
    return null;
  }
};

/** Запрос к API корзины. Любой из них возвращает корзину целиком. */
const requestCart = async (path: string, init?: RequestInit): Promise<Cart> => {
  const response = await fetch(`${API_URL}/v1/cart${path}`, { credentials: "include", ...init });

  if (!response.ok) throw new Error(await readErrorMessage(response));

  return response.json();
};

/** Корзина посетителя. */
export const fetchCart = (signal?: AbortSignal) => requestCart("", { signal });

/** Добавить товар в корзину. */
export const addCartItem = (productId: number, quantity: number, signal?: AbortSignal) =>
  requestCart("/items", {
    method: "POST",
    signal,
    headers: JSON_HEADERS,
    body: JSON.stringify({ product_id: productId, quantity }),
  });

/** Задать количество товара в корзине. */
export const setCartItemQuantity = (productId: number, quantity: number, signal?: AbortSignal) =>
  requestCart(`/items/${productId}`, {
    method: "PATCH",
    signal,
    headers: JSON_HEADERS,
    body: JSON.stringify({ quantity }),
  });

/** Удалить товар из корзины. */
export const removeCartItem = (productId: number, signal?: AbortSignal) =>
  requestCart(`/items/${productId}`, { method: "DELETE", signal });
