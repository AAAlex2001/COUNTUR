"use client";

import { useRouter } from "next/navigation";
import { useState } from "react";
import { logout, useUser } from "@/entities/user";
import { errorMessage } from "@/shared/lib/errors";
import { useToast } from "@/shared/ui/toaster";

/** Выход из аккаунта с возвратом на главную. */
export const useLogout = () => {
  const router = useRouter();
  const { setUser } = useUser();
  const toast = useToast();
  const [pending, setPending] = useState(false);

  /** Завершить сессию и открыть главную. */
  const exit = async () => {
    setPending(true);

    try {
      await logout();
      setUser(null);
      toast({ text: "Вы вышли из аккаунта" });
      router.push("/");
    } catch (failure) {
      toast({ text: errorMessage(failure, "Не удалось выйти"), tone: "error" });
    } finally {
      setPending(false);
    }
  };

  return { pending, exit };
};
