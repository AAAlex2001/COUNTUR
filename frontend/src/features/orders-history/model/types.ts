import type { Order, OrderStatus } from "@/entities/order";

export type OrdersFilter = "all" | "processing" | "shipped" | "completed" | "canceled";

export type OrdersFilterOption = {
  value: OrdersFilter;
  label: string;
  statuses: OrderStatus[] | null;
};

export type OrdersState = {
  orders: Order[];
  status: "loading" | "ready" | "error";
  filter: OrdersFilter;
};

export type OrdersAction =
  | { type: "load/success"; orders: Order[] }
  | { type: "load/error" }
  | { type: "filter/change"; filter: OrdersFilter };
