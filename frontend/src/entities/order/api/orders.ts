import { API_URL, readErrorMessage } from "@/shared/api";
import type { Order, OrderList } from "../model/types";

/** Заказы текущего покупателя, свежие первыми. */
export async function fetchOrders(signal?: AbortSignal): Promise<Order[]> {
  const orders: Order[] = [];

  while (true) {
    const response = await fetch(`${API_URL}/v1/orders?limit=100&offset=${orders.length}`, {
      credentials: "include",
      signal,
    });

    if (!response.ok) throw new Error(await readErrorMessage(response));

    const page: OrderList = await response.json();
    orders.push(...page.orders);
    if (orders.length >= page.total || !page.orders.length) return orders;
  }
}
