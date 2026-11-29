"use client";

import { createContext, useContext, useEffect, useState, type ReactNode } from "react";
import { usePendingItems } from "@/shared/lib/use-pending-items";
import { fetchSubscriptions, subscribeToStock, unsubscribeFromStock } from "../api/subscriptions";

/** Состояние загрузки подписок. */
type SubscriptionsStatus = "loading" | "ready" | "error";

/** Подписки на поступление и действия с ними, которые раздаёт StockSubscriptionsProvider. */
type StockSubscriptions = {
  productIds: number[];
  status: SubscriptionsStatus;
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

/** Хранит подписки покупателя на поступление товаров. После смены аккаунта перечитывает их. */
export const StockSubscriptionsProvider = ({ signedIn, session, children }: StockSubscriptionsProviderProps) => {
  const [owner, setOwner] = useState(session);
  const [productIds, setProductIds] = useState<number[]>([]);
  const [status, setStatus] = useState<SubscriptionsStatus>(signedIn ? "loading" : "ready");
  const { savingIds, start, finish } = usePendingItems(session);

  // Сменился аккаунт: подписки прежнего покупателя забываем и читаем заново.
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
        if (controller.signal.aborted || session.aborted) return;
        setStatus("error");
      });

    return () => controller.abort();
  }, [status, signedIn, session]);

  /** Подписать покупателя на товар или отменить подписку. */
  async function saveSubscription(productId: number, subscribed: boolean) {
    if (!signedIn || session.aborted) return false;
    if (!start(productId)) return false;

    try {
      if (subscribed) await subscribeToStock(productId, session);
      else await unsubscribeFromStock(productId, session);

      if (session.aborted) return false;
      setProductIds((ids) => (subscribed ? [...ids, productId] : ids.filter((id) => id !== productId)));
      return true;
    } finally {
      finish(productId);
    }
  }

  const value: StockSubscriptions = {
    productIds,
    status,
    reload: () => setStatus("loading"),
    savingIds,
    saveSubscription,
  };

  return <StockSubscriptionsContext.Provider value={value}>{children}</StockSubscriptionsContext.Provider>;
};

/** Получить подписки покупателя из StockSubscriptionsProvider. */
export const useStockSubscriptions = (): StockSubscriptions => {
  const value = useContext(StockSubscriptionsContext);

  if (!value) {
    throw new Error("useStockSubscriptions можно вызывать только внутри StockSubscriptionsProvider");
  }

  return value;
};
