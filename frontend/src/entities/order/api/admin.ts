import { adminRequest, jsonBody } from "@/shared/api";
import { pageQuery } from "@/shared/api/pagination";
import type { Order, OrderChanges, OrderList } from "../model/types";

/** Загрузить заказы покупателя. */
export async function fetchUserOrders(
  userId: number,
  limit: number,
  offset: number,
  signal?: AbortSignal,
): Promise<OrderList> {
  const query = pageQuery(limit, offset);
  const response = await adminRequest(`/users/${userId}/orders?${query}`, { signal });
  return response.json();
}

/** Сохранить изменения заказа. */
export async function updateOrder(orderId: number, changes: OrderChanges): Promise<Order> {
  const response = await adminRequest(`/orders/${orderId}`, jsonBody("PATCH", changes));
  return response.json();
}
