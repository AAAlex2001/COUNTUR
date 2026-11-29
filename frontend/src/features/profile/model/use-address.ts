"use client";

import { useReducer } from "react";
import { useUser, type User } from "@/entities/user";
import { errorMessage } from "@/shared/lib/errors";
import { useToast } from "@/shared/ui/toaster";
import { INITIAL_ADDRESS, addressReducer } from "./reducer";

/** Адрес доставки в аккаунте: показ, правка на месте и сохранение. */
export const useAddress = (user: User) => {
  const { saveProfile } = useUser();
  const toast = useToast();
  const [state, dispatch] = useReducer(addressReducer, INITIAL_ADDRESS);

  /** Открыть правку с текущим адресом. */
  const openEdit = () => dispatch({ type: "edit/open", draft: user.address ?? "" });
  /** Закрыть правку без сохранения. */
  const closeEdit = () => dispatch({ type: "edit/close" });
  /** Изменить набранный адрес. */
  const changeDraft = (value: string) => dispatch({ type: "draft/change", value });

  /** Сохранить адрес. Пустое поле удаляет адрес. */
  const save = async () => {
    if (state.pending) return;

    dispatch({ type: "save/start" });

    try {
      await saveProfile({ address: state.draft.trim() || null });
      dispatch({ type: "save/success" });
      toast({ text: "Адрес сохранён" });
    } catch (failure) {
      dispatch({ type: "save/error" });
      toast({ text: errorMessage(failure, "Не удалось сохранить адрес"), tone: "error" });
    }
  };

  return { state, openEdit, closeEdit, changeDraft, save };
};
