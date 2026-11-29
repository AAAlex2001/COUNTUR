"use client";

import { useEffect, useReducer } from "react";
import { fetchContactsSettings, saveContactsSettings } from "@/entities/contacts";
import { errorMessage } from "@/shared/lib/errors";
import { useToast } from "@/shared/ui/toaster";
import { contactsReducer, INITIAL_CONTACTS } from "./reducer";
import type { ChangeContact } from "./types";

/** Редактировать контакты магазина: загрузка, поля и сохранение. */
export const useContactsSettings = () => {
  const toast = useToast();
  const [state, dispatch] = useReducer(contactsReducer, INITIAL_CONTACTS);
  const { status, settings, saving } = state;

  useEffect(() => {
    if (status !== "loading") return;
    const controller = new AbortController();

    fetchContactsSettings(controller.signal)
      .then((saved) => {
        if (!controller.signal.aborted) dispatch({ type: "load/success", settings: saved });
      })
      .catch(() => {
        if (!controller.signal.aborted) dispatch({ type: "load/error" });
      });

    return () => controller.abort();
  }, [status]);

  const retry = () => dispatch({ type: "load/start" });

  /** Изменить текстовое поле или переключатель контактов. */
  const change: ChangeContact = (name, value) =>
    dispatch({ type: "fields/change", changes: { [name]: value } });

  /** Сохранить контакты. Повторная отправка во время запроса ничего не делает. */
  const save = async () => {
    if (!settings || saving) return;

    dispatch({ type: "save/start" });

    try {
      dispatch({ type: "save/success", settings: await saveContactsSettings(settings) });
      toast({ text: "Контакты сохранены" });
    } catch (failure) {
      dispatch({ type: "save/error" });
      toast({ text: errorMessage(failure, "Не удалось сохранить контакты"), tone: "error" });
    }
  };

  return { settings, failed: status === "failed", retry, saving, change, save };
};
