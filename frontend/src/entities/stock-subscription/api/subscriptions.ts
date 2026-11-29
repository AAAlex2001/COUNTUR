import { apiRequest } from "@/shared/api";

/** Прочитать подписки покупателя. */
export async function fetchSubscriptions(signal: AbortSignal): Promise<number[]> {
  const response = await apiRequest("/v1/stock-subscriptions", { cache: "no-store", signal });

  return response.json();
}

/** Подписаться на поступление. */
export async function subscribeToStock(productId: number, signal?: AbortSignal): Promise<void> {
  await apiRequest(`/v1/stock-subscriptions/${productId}`, { method: "PUT", signal });
}

/** Отменить подписку на поступление. */
export async function unsubscribeFromStock(productId: number, signal?: AbortSignal): Promise<void> {
  await apiRequest(`/v1/stock-subscriptions/${productId}`, { method: "DELETE", signal });
}
