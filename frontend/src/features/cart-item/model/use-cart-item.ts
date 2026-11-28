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

  const changeQuantity = async (quantity: number) => {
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

  const remove = async () => {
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

  const askRemove = () => setConfirming(true);
  const cancelRemove = () => setConfirming(false);

  return { pending, confirming, changeQuantity, remove, askRemove, cancelRemove };
};
