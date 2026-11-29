"use client";

import { useFavorites } from "@/entities/favorite";
import type { ProductCardData } from "@/entities/product";
import { useUser } from "@/entities/user";
import { errorMessage } from "@/shared/lib/errors";
import { useToast } from "@/shared/ui/toaster";

/** Добавление товара в избранное и удаление из него. Без входа открывает окно входа. */
export const useToggleFavorite = (product: ProductCardData) => {
  const { user, openAuth, sessionSignal } = useUser();
  const { ids, loaded, error, reload, savingIds, saveFavorite } = useFavorites();
  const toast = useToast();
  const pending = savingIds.includes(product.id) || !loaded;
  const active = ids.includes(product.id);

  /** Добавить товар в избранное или убрать из него. */
  const toggle = async () => {
    if (!user) {
      openAuth();

      return;
    }

    if (pending) return;
    if (error) {
      reload();
      toast({ text: "Не удалось загрузить избранное. Обновляем список.", tone: "error" });
      return;
    }

    try {
      const saved = await saveFavorite(product, !active);
      if (!saved) return;

      toast({ text: active ? "Товар убран из избранного" : "Товар добавлен в избранное" });
    } catch (failure) {
      if (sessionSignal.aborted) return;
      toast({ text: errorMessage(failure, "Не удалось изменить избранное"), tone: "error" });
    }
  };

  return { pending, active, toggle };
};
