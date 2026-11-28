import type { OrdersAction, OrdersState } from "./types";

/** Обновляет список заказов покупателя. */
export const ordersReducer = (state: OrdersState, action: OrdersAction): OrdersState => {
  switch (action.type) {
    case "load/finish":
      return { ...state, orders: action.orders, status: "ready" };

    case "load/error":
      return { ...state, status: "error" };

    case "filter/change":
      return { ...state, filter: action.filter };

    default:
      return state;
  }
};
