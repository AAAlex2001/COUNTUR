"use client";

import { useEffect, useState } from "react";
import { fetchUserOrders, updateOrder, type Order, type OrderChanges } from "@/entities/order";
import { errorMessage } from "@/shared/lib/errors";
import { useToast } from "@/shared/ui/toaster";
import { PAGE_SIZE, useUserPage } from "./use-user-page";

/** Загрузить заказы покупателя для админки. */
export function useUserOrders(userId: number) {
  const [items, setItems] = useState<Order[]>([]);
  const [savingIds, setSavingIds] = useState<number[]>([]);
  const toast = useToast();

  const { state, pages, openPage, dispatch } = useUserPage();
  const page = state.page;

  useEffect(() => {
    const controller = new AbortController();
    const offset = (page - 1) * PAGE_SIZE;

    fetchUserOrders(userId, PAGE_SIZE, offset, controller.signal)
      .then((result) => {
        if (controller.signal.aborted) return;
        setItems(result.orders);
        dispatch({ type: "loaded", total: result.total });
      })
      .catch(() => {
        if (!controller.signal.aborted) dispatch({ type: "failed" });
      });

    return () => controller.abort();
  }, [userId, page, dispatch]);


  /** Сохранить изменения заказа. */
  async function save(orderId: number, changes: OrderChanges) {
    if (savingIds.includes(orderId)) return;
    setSavingIds((ids) => [...ids, orderId]);

    try {
      const updated = await updateOrder(orderId, changes);
      setItems((orders) => orders.map((order) => order.id === orderId ? updated : order));
      toast({ text: "Заказ обновлён" });
    } catch (error) {
      toast({ text: errorMessage(error, "Не удалось изменить заказ"), tone: "error" });
    } finally {
      setSavingIds((ids) => ids.filter((id) => id !== orderId));
    }
  }

  return { state, pages, openPage, items, savingIds, save };
}
