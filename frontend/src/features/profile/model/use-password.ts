"use client";

import { useReducer } from "react";
import { changePassword, useUser } from "@/entities/user";
import { errorMessage } from "@/shared/lib/errors";
import { useToast } from "@/shared/ui/toaster";
import { INITIAL_PASSWORD, passwordReducer } from "./reducer";
import type { PasswordFields } from "./types";
import { validatePassword } from "./validate";

/** Окно смены пароля: открыть, заполнить, сохранить. */
export const usePassword = () => {
  const { setUser } = useUser();
  const toast = useToast();
  const [state, dispatch] = useReducer(passwordReducer, INITIAL_PASSWORD);

  /** Открыть окно с пустыми полями. */
  const open = () => dispatch({ type: "modal/open" });
  /** Закрыть окно. */
  const close = () => dispatch({ type: "modal/close" });
  /** Изменить поля формы. */
  const change = (changes: Partial<PasswordFields>) => dispatch({ type: "fields/change", changes });

  /** Проверить поля и сменить пароль. После смены покупатель выходит из аккаунта. */
  const save = async () => {
    if (state.pending) return;

    const error = validatePassword(state.fields);

    if (error) {
      toast({ text: error, tone: "error" });

      return;
    }

    dispatch({ type: "save/start" });

    try {
      await changePassword(state.fields.current, state.fields.next);
      dispatch({ type: "save/success" });
      setUser(null);
      toast({ text: "Пароль изменён" });
    } catch (failure) {
      dispatch({ type: "save/error" });
      toast({ text: errorMessage(failure, "Не удалось изменить пароль"), tone: "error" });
    }
  };

  return { state, open, close, change, save };
};
