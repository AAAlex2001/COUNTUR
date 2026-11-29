"use client";

import { useState } from "react";
import { useCart } from "@/entities/cart";
import { useUser } from "@/entities/user";
import { errorMessage } from "@/shared/lib/errors";
import { useToast } from "@/shared/ui/toaster";

/** Изменение строки корзины: количество и удаление через подтверждение. */
export const useCartItem = (productId: number) => {
  const { removeItem, setQuantity } = useCart();
  const { sessionSignal } = useUser();
  const toast = useToast();
  const [pending, setPending] = useState(false);
  const [confirming, setConfirming] = useState(false);

  /** Сохранить новое количество. При ошибке строка показывает прежнее. */
  const changeQuantity = async (quantity: number) => {
    if (pending) return;

    setPending(true);

    try {
      await setQuantity(productId, quantity);
    } catch (failure) {
      if (sessionSignal.aborted) return;
      toast({ text: errorMessage(failure, "Не удалось изменить количество"), tone: "error" });
    } finally {
      setPending(false);
    }
  };

  /** Удалить товар после подтверждения. */
  const remove = async () => {
    if (pending) return;

    setConfirming(false);
    setPending(true);

    try {
      const removed = await removeItem(productId);
      if (removed) toast({ text: "Товар удалён из корзины" });
    } catch (failure) {
      if (sessionSignal.aborted) return;
      toast({ text: errorMessage(failure, "Не удалось удалить товар"), tone: "error" });
    } finally {
      setPending(false);
    }
  };

  /** Открыть подтверждение удаления. */
  const askRemove = () => setConfirming(true);
  /** Закрыть подтверждение, ничего не удаляя. */
  const cancelRemove = () => setConfirming(false);

  return { pending, confirming, changeQuantity, remove, askRemove, cancelRemove };
};
