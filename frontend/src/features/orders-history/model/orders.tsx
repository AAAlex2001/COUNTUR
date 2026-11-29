"use client";

import { createContext, useContext, useEffect, useReducer, type ReactNode } from "react";
import { fetchOrders } from "@/entities/order";
import { INITIAL_ORDERS, ordersReducer } from "./reducer";
import type { OrdersFilter, OrdersState } from "./types";

type OrdersValue = OrdersState & {
  changeFilter: (filter: OrdersFilter) => void;
};

const OrdersContext = createContext<OrdersValue | null>(null);

type OrdersProviderProps = {
  children: ReactNode;
};

/** Заказы покупателя для кабинета: один запрос на сайдбар и страницу заказов. */
export const OrdersProvider = ({ children }: OrdersProviderProps) => {
  const [state, dispatch] = useReducer(ordersReducer, INITIAL_ORDERS);

  useEffect(() => {
    const controller = new AbortController();
    fetchOrders(controller.signal)
      .then((orders) => dispatch({ type: "load/success", orders }))
      .catch(() => {
        if (!controller.signal.aborted) dispatch({ type: "load/error" });
      });

    return () => controller.abort();
  }, []);

  /** Показать заказы с выбранным статусом. */
  const changeFilter = (filter: OrdersFilter) => dispatch({ type: "filter/change", filter });

  return (
    <OrdersContext.Provider value={{ ...state, changeFilter }}>{children}</OrdersContext.Provider>
  );
};

/** Заказы из OrdersProvider. */
export const useOrders = (): OrdersValue => {
  const value = useContext(OrdersContext);

  if (!value) {
    throw new Error("useOrders можно вызывать только внутри OrdersProvider");
  }

  return value;
};
