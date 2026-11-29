"use client";

import { useReducer } from "react";
import { login, register, useUser } from "@/entities/user";
import { errorMessage } from "@/shared/lib/errors";
import { useToast } from "@/shared/ui/toaster";
import { INITIAL_AUTH, authReducer } from "./reducer";
import type { AuthFields, AuthTab } from "./types";
import { validateAuth } from "./validate";

/** Окно входа и регистрации: вкладки, поля и отправка. После успеха сессия сразу активна. */
export const useAuth = () => {
  const { setUser, closeAuth } = useUser();
  const toast = useToast();
  const [state, dispatch] = useReducer(authReducer, INITIAL_AUTH);
  const { tab, fields } = state;

  /** Переключить вкладку «Вход» / «Регистрация». */
  const changeTab = (next: AuthTab) => dispatch({ type: "tab/change", tab: next });
  /** Изменить поля формы. */
  const change = (changes: Partial<AuthFields>) => dispatch({ type: "fields/change", changes });
  /** Показать или скрыть пароль. */
  const togglePassword = () => dispatch({ type: "password/toggle" });

  /** Проверить поля и войти или зарегистрироваться. */
  const submit = async () => {
    if (state.pending) return;

    const error = validateAuth(tab, fields);

    if (error) {
      toast({ text: error, tone: "error" });

      return;
    }

    dispatch({ type: "submit/start" });

    try {
      const email = fields.email.trim();
      const user =
        tab === "login"
          ? await login(email, fields.password)
          : await register(fields.name.trim(), email, fields.password);
      const greeting = tab === "login" ? "С возвращением" : "Добро пожаловать";

      dispatch({ type: "submit/success" });
      setUser(user);
      closeAuth();
      toast({ text: `${greeting}, ${user.name}` });
    } catch (failure) {
      dispatch({ type: "submit/error" });
      toast({ text: errorMessage(failure, "Не удалось войти"), tone: "error" });
    }
  };

  return { state, changeTab, change, togglePassword, submit };
};
