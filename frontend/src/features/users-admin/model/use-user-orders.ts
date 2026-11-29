"use client";

import { useEffect, useReducer, useState } from "react";
import { fetchUserOrders, updateOrder, type Order, type OrderChanges } from "@/entities/order";
import { errorMessage } from "@/shared/lib/errors";
import { useToast } from "@/shared/ui/toaster";
import { INITIAL_PAGE, pageReducer } from "./reducer";

const PAGE_SIZE = 10;

/** Заказы покупателя в админке: листание и смена статусов и трек-номера. */
export const useUserOrders = (userId: number) => {
  const toast = useToast();
  const [items, setItems] = useState<Order[]>([]);
  const [savingIds, setSavingIds] = useState<number[]>([]);
  const [state, dispatch] = useReducer(pageReducer, INITIAL_PAGE);
  const { page, loading } = state;

  useEffect(() => {
    if (!loading) return;
    const controller = new AbortController();

    fetchUserOrders(userId, PAGE_SIZE, (page - 1) * PAGE_SIZE, controller.signal)
      .then((result) => {
        if (controller.signal.aborted) return;
        setItems(result.orders);
        dispatch({ type: "load/success", total: result.total });
      })
      .catch(() => {
        if (!controller.signal.aborted) dispatch({ type: "load/error" });
      });

    return () => controller.abort();
  }, [userId, page, loading]);

  const openPage = (nextPage: number) => dispatch({ type: "load/start", page: nextPage });
  const pages = Math.ceil(state.total / PAGE_SIZE);

  /** Сохранить изменения заказа. Повторное изменение того же заказа во время запроса ничего не делает. */
  const save = async (orderId: number, changes: OrderChanges) => {
    if (savingIds.includes(orderId)) return;

    setSavingIds((ids) => [...ids, orderId]);

    try {
      const updated = await updateOrder(orderId, changes);
      setItems((orders) => orders.map((order) => (order.id === orderId ? updated : order)));
      toast({ text: "Заказ обновлён" });
    } catch (failure) {
      toast({ text: errorMessage(failure, "Не удалось изменить заказ"), tone: "error" });
    } finally {
      setSavingIds((ids) => ids.filter((id) => id !== orderId));
    }
  };

  return { state, pages, openPage, items, savingIds, save };
};
