"use client";

import { useStockSubscriptions } from "@/entities/stock-subscription";
import { useUser } from "@/entities/user";
import { errorMessage } from "@/shared/lib/errors";
import { useToast } from "@/shared/ui/toaster";

/** Подписка на письмо о поступлении товара. Без входа открывает окно входа. */
export const useStockNotification = (productId: number) => {
  const { user, openAuth, sessionSignal } = useUser();
  const { productIds, status, reload, savingIds, saveSubscription } = useStockSubscriptions();
  const toast = useToast();
  const pending = savingIds.includes(productId) || status === "loading";
  const subscribed = productIds.includes(productId);

  /** Подписаться на поступление или отменить подписку. */
  const toggle = async () => {
    if (!user) {
      openAuth();
      return;
    }

    if (pending) return;
    if (status === "error") {
      reload();
      toast({ text: "Не удалось загрузить подписки. Обновляем список.", tone: "error" });
      return;
    }

    try {
      const saved = await saveSubscription(productId, !subscribed);
      if (!saved) return;

      toast({ text: subscribed ? "Уведомление отключено" : "Сообщим на почту, когда товар появится" });
    } catch (error) {
      if (sessionSignal.aborted) return;
      toast({ text: errorMessage(error, "Не удалось изменить подписку"), tone: "error" });
    }
  };

  return { pending, subscribed, toggle };
};
