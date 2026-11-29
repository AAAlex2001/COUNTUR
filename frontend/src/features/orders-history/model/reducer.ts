import type { OrdersAction, OrdersState } from "./types";

export const INITIAL_ORDERS: OrdersState = {
  orders: [],
  status: "loading",
  filter: "all",
};

/** Обновляет список заказов покупателя. */
export const ordersReducer = (state: OrdersState, action: OrdersAction): OrdersState => {
  switch (action.type) {
    case "load/success":
      return { ...state, orders: action.orders, status: "ready" };

    case "load/error":
      return { ...state, status: "error" };

    case "filter/change":
      return { ...state, filter: action.filter };

    default:
      return state;
  }
};
