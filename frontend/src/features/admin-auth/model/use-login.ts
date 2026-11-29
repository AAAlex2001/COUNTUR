"use client";

import { useRouter } from "next/navigation";
import { useReducer } from "react";
import { login } from "@/entities/admin";
import { ADMIN_PRODUCTS_PATH } from "@/shared/lib/admin-paths";
import { errorMessage } from "@/shared/lib/errors";
import { useToast } from "@/shared/ui/toaster";
import { INITIAL_LOGIN, loginReducer } from "./reducer";
import type { LoginFields } from "./types";

/** Форма входа в админку: поля и отправка. После входа открывает список товаров. */
export const useLogin = () => {
  const router = useRouter();
  const toast = useToast();
  const [state, dispatch] = useReducer(loginReducer, INITIAL_LOGIN);

  const change = (changes: Partial<LoginFields>) => dispatch({ type: "fields/change", changes });

  /** Проверить логин и пароль. Повторная отправка во время запроса ничего не делает. */
  const submit = async () => {
    if (state.pending) return;

    dispatch({ type: "submit/start" });

    try {
      await login(state.login, state.password);
      router.replace(ADMIN_PRODUCTS_PATH);
    } catch (failure) {
      dispatch({ type: "submit/error" });
      toast({ text: errorMessage(failure, "Не удалось войти"), tone: "error" });
    }
  };

  return { state, change, submit };
};
