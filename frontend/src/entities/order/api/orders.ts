import { apiRequest } from "@/shared/api";
import type { Order, OrderList } from "../model/types";

/** Заказы текущего покупателя, свежие первыми. */
export async function fetchOrders(signal?: AbortSignal): Promise<Order[]> {
  const orders: Order[] = [];

  while (true) {
    const response = await apiRequest(`/v1/orders?limit=100&offset=${orders.length}`, { signal });
    const page: OrderList = await response.json();

    orders.push(...page.orders);
    if (orders.length >= page.total || !page.orders.length) return orders;
  }
}
