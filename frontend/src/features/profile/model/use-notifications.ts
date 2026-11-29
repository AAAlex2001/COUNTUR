"use client";

import { useState } from "react";
import { useUser, type UserChanges } from "@/entities/user";
import { errorMessage } from "@/shared/lib/errors";
import { useToast } from "@/shared/ui/toaster";

/** Переключатели уведомлений: каждое изменение сразу сохраняется в аккаунт. */
export const useNotifications = () => {
  const { saveProfile } = useUser();
  const toast = useToast();
  const [pending, setPending] = useState(false);

  /** Сохранить переключатель. При ошибке он остаётся в прежнем положении. */
  const toggle = async (changes: UserChanges) => {
    if (pending) return;

    setPending(true);

    try {
      await saveProfile(changes);
    } catch (failure) {
      toast({ text: errorMessage(failure, "Не удалось сохранить настройку"), tone: "error" });
    } finally {
      setPending(false);
    }
  };

  return { pending, toggle };
};
