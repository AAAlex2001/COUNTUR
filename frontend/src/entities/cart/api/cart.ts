import { apiRequest, jsonBody } from "@/shared/api";
import { getServerResponse } from "@/shared/api/server";
import type { Cart } from "../model/types";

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
  const response = await apiRequest(`/v1/cart${path}`, init);

  return response.json();
};

/** Корзина посетителя. */
export const fetchCart = (signal?: AbortSignal) => requestCart("", { signal });

/** Добавить товар в корзину. */
export const addCartItem = (productId: number, quantity: number, signal?: AbortSignal) =>
  requestCart("/items", { ...jsonBody("POST", { product_id: productId, quantity }), signal });

/** Задать количество товара в корзине. */
export const setCartItemQuantity = (productId: number, quantity: number, signal?: AbortSignal) =>
  requestCart(`/items/${productId}`, { ...jsonBody("PATCH", { quantity }), signal });

/** Удалить товар из корзины. */
export const removeCartItem = (productId: number, signal?: AbortSignal) =>
  requestCart(`/items/${productId}`, { method: "DELETE", signal });
