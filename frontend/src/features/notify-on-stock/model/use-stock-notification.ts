"use client";

import { useStockSubscriptions } from "@/entities/stock-subscription";
import { useUser } from "@/entities/user";
import { errorMessage } from "@/shared/lib/errors";
import { useToast } from "@/shared/ui/toaster";

/** Управлять уведомлением о поступлении. */
export function useStockNotification(productId: number) {
  const { user, openAuth, sessionSignal } = useUser();
  const { productIds, status, reload, savingIds, saveSubscription } = useStockSubscriptions();
  const saving = savingIds.includes(productId);
  const toast = useToast();
  const subscribed = productIds.includes(productId);

  /** Сохранить выбор покупателя. */
  async function toggle() {
    if (!user) {
      openAuth();
      return;
    }

    if (status === "error") {
      toast({ text: "Не удалось загрузить подписки. Обновляем список.", tone: "error" });
      reload();
      return;
    }

    if (saving || status === "loading") return;

    try {
      const saved = await saveSubscription(productId, !subscribed);
      if (!saved) return;

      toast({ text: subscribed ? "Уведомление отключено" : "Сообщим на почту, когда товар появится" });
    } catch (error) {
      if (sessionSignal.aborted) return;
      toast({ text: errorMessage(error, "Не удалось изменить подписку"), tone: "error" });
    }
  }

  return { subscribed, toggle, pending: saving || status === "loading" };
}
