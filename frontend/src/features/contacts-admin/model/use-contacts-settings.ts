"use client";

import { useEffect, useState } from "react";
import { fetchContactsSettings, saveContactsSettings, type ContactsSettings } from "@/entities/contacts";
import { errorMessage } from "@/shared/lib/errors";
import { useToast } from "@/shared/ui/toaster";
import type { ChangeContact } from "./types";

/** Редактировать контакты магазина. */
export function useContactsSettings() {
  const [draft, setDraft] = useState<ContactsSettings | null>(null);
  const [saving, setSaving] = useState(false);
  const [failed, setFailed] = useState(false);
  const toast = useToast();

  useEffect(() => {
    if (draft || failed) return;
    const controller = new AbortController();

    fetchContactsSettings(controller.signal)
      .then((saved) => {
        if (!controller.signal.aborted) setDraft(saved);
      })
      .catch((error) => {
        if (controller.signal.aborted) return;
        setFailed(true);
        toast({ text: errorMessage(error, "Не удалось загрузить контакты"), tone: "error" });
      });

    return () => controller.abort();
  }, [draft, failed, toast]);

  const retry = () => setFailed(false);

  /** Изменить контактное поле. */
  const changeField: ChangeContact = (name, value) => {
    setDraft((current) => current && { ...current, [name]: value });
  };

  /** Сохранить контакты. */
  async function save() {
    if (!draft || saving) return;
    setSaving(true);

    try {
      setDraft(await saveContactsSettings(draft));
      toast({ text: "Контакты сохранены" });
    } catch (error) {
      toast({ text: errorMessage(error, "Не удалось сохранить контакты"), tone: "error" });
    } finally {
      setSaving(false);
    }
  }

  return { settings: draft, failed, retry, saving, change: changeField, save };
}
