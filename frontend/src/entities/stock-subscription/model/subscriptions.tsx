"use client";

import { createContext, useContext, useEffect, useState, type ReactNode } from "react";
import { usePendingItems } from "@/shared/lib/use-pending-items";
import { fetchSubscriptions, subscribeToStock, unsubscribeFromStock } from "../api/subscriptions";

type StockSubscriptions = {
  productIds: number[];
  status: "loading" | "ready" | "error";
  reload: () => void;
  savingIds: number[];
  saveSubscription: (productId: number, subscribed: boolean) => Promise<boolean>;
};

const StockSubscriptionsContext = createContext<StockSubscriptions | null>(null);

type StockSubscriptionsProviderProps = {
  signedIn: boolean;
  session: AbortSignal;
  children: ReactNode;
};

/** Хранить подписки покупателя. */
export function StockSubscriptionsProvider({ signedIn, session, children }: StockSubscriptionsProviderProps) {
  const [owner, setOwner] = useState(session);
  const [productIds, setProductIds] = useState<number[]>([]);
  const [status, setStatus] = useState<StockSubscriptions["status"]>(signedIn ? "loading" : "ready");
  const { savingIds, start, finish } = usePendingItems(session);

  if (owner !== session) {
    setOwner(session);
    setProductIds([]);
    setStatus(signedIn ? "loading" : "ready");
  }

  useEffect(() => {
    if (status !== "loading" || !signedIn) return;
    const controller = new AbortController();

    fetchSubscriptions(controller.signal)
      .then((ids) => {
        if (controller.signal.aborted || session.aborted) return;
        setProductIds(ids);
        setStatus("ready");
      })
      .catch(() => {
        if (!controller.signal.aborted && !session.aborted) setStatus("error");
      });

    return () => controller.abort();
  }, [status, signedIn, session]);

  /** Подписать покупателя на товар или отменить подписку. */
  async function saveSubscription(id: number, subscribed: boolean) {
    if (!signedIn || session.aborted || !start(id)) return false;

    try {
      if (subscribed) await subscribeToStock(id, session);
      else await unsubscribeFromStock(id, session);

      if (session.aborted) return false;
      setProductIds((ids) => subscribed ? [...ids, id] : ids.filter((item) => item !== id));
      return true;
    } finally {
      finish(id);
    }
  }

  const value = { productIds, status, savingIds, saveSubscription, reload: () => setStatus("loading") };

  return <StockSubscriptionsContext.Provider value={value}>{children}</StockSubscriptionsContext.Provider>;
}

/** Получить подписки покупателя. */
export function useStockSubscriptions() {
  const subscriptions = useContext(StockSubscriptionsContext);
  if (!subscriptions) throw new Error("Для подписок нужен StockSubscriptionsProvider");

  return subscriptions;
}
