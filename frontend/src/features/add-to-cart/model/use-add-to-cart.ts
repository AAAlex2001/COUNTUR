"use client";

import { useState } from "react";
import { useCart } from "@/entities/cart";
import { useUser } from "@/entities/user";
import { errorMessage } from "@/shared/lib/errors";
import { useToast } from "@/shared/ui/toaster";

/** Добавление товара в корзину. Без входа открывает окно входа. */
export const useAddToCart = (productId: number) => {
  const { user, openAuth, sessionSignal } = useUser();
  const { addItem } = useCart();
  const toast = useToast();
  const [pending, setPending] = useState(false);

  /** Добавить quantity штук. Возвращает true, если получилось. */
  const add = async (quantity: number): Promise<boolean> => {
    if (pending) return false;
    if (!user) {
      openAuth();

      return false;
    }

    setPending(true);

    try {
      const added = await addItem(productId, quantity);
      if (!added) return false;
      toast({ text: "Товар добавлен в корзину" });

      return true;
    } catch (failure) {
      if (sessionSignal.aborted) return false;
      toast({ text: errorMessage(failure, "Не удалось добавить товар в корзину"), tone: "error" });

      return false;
    } finally {
      setPending(false);
    }
  };

  return { pending, add };
};
