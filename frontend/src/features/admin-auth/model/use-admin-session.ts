"use client";

import { useRouter } from "next/navigation";
import { useEffect, useState } from "react";
import { fetchMe, logout } from "@/entities/admin";
import { ADMIN_LOGIN_PATH } from "@/shared/lib/admin-paths";
import { errorMessage } from "@/shared/lib/errors";
import { useToast } from "@/shared/ui/toaster";

/** Проверка входа в админку. Без входа уводит на страницу входа. */
export const useAdminSession = () => {
  const router = useRouter();
  const toast = useToast();
  const [ready, setReady] = useState(false);

  useEffect(() => {
    let active = true;

    fetchMe()
      .then(() => {
        if (active) setReady(true);
      })
      .catch(() => {
        if (active) router.replace(ADMIN_LOGIN_PATH);
      });

    return () => {
      active = false;
    };
  }, [router]);

  /** Выйти из админки и открыть страницу входа. */
  const exit = async () => {
    try {
      await logout();
      router.replace(ADMIN_LOGIN_PATH);
    } catch (failure) {
      toast({ text: errorMessage(failure, "Не удалось выйти из админки"), tone: "error" });
    }
  };

  return { ready, exit };
};
