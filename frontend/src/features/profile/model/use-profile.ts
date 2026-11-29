"use client";

import { useReducer } from "react";
import { useUser, type User } from "@/entities/user";
import { errorMessage } from "@/shared/lib/errors";
import { useToast } from "@/shared/ui/toaster";
import { profileReducer } from "./reducer";
import type { ProfileFields } from "./types";
import { validateProfile } from "./validate";

/** Поля формы из профиля. */
const toFields = (user: User): ProfileFields => ({
  name: user.name,
  lastName: user.last_name ?? "",
  phone: user.phone ?? "",
  email: user.email,
});

/** Личные данные: имя, фамилия, телефон и email с сохранением в аккаунт. */
export const useProfile = (user: User) => {
  const { saveProfile } = useUser();
  const toast = useToast();
  const [state, dispatch] = useReducer(profileReducer, {
    fields: toFields(user),
    pending: false,
  });

  /** Изменить поля формы. */
  const change = (changes: Partial<ProfileFields>) => dispatch({ type: "fields/change", changes });
  /** Вернуть поля к сохранённому профилю. */
  const reset = () => dispatch({ type: "fields/reset", fields: toFields(user) });

  /** Проверить имя и сохранить личные данные. */
  const save = async () => {
    if (state.pending) return;

    const { fields } = state;
    const error = validateProfile(fields);

    if (error) {
      toast({ text: error, tone: "error" });

      return;
    }

    dispatch({ type: "save/start" });

    try {
      const updated = await saveProfile({
        name: fields.name,
        last_name: fields.lastName || null,
        phone: fields.phone || null,
        email: fields.email,
      });

      dispatch({ type: "save/success", fields: toFields(updated) });
      toast({ text: "Данные сохранены" });
    } catch (failure) {
      dispatch({ type: "save/error" });
      toast({ text: errorMessage(failure, "Не удалось сохранить данные"), tone: "error" });
    }
  };

  return { state, change, reset, save };
};
