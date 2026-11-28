"use client";

import { useEffect, useState } from "react";
import { fetchHeroContent, saveHeroContent, type HeroStatistic, type HeroContent } from "@/entities/landing";
import { errorMessage } from "@/shared/lib/errors";
import { useToast } from "@/shared/ui/toaster";

const MAX_STATISTICS = 8;

/** Редактировать тексты первого экрана. */
export function useHeroContent() {
  const [draft, setDraft] = useState<HeroContent | null>(null);
  const [saving, setSaving] = useState(false);
  const [failed, setFailed] = useState(false);
  const toast = useToast();

  useEffect(() => {
    if (draft || failed) return;
    const controller = new AbortController();

    fetchHeroContent(controller.signal)
      .then((saved) => {
        if (!controller.signal.aborted) setDraft(saved);
      })
      .catch((error) => {
        if (controller.signal.aborted) return;
        setFailed(true);
        toast({ text: errorMessage(error, "Не удалось загрузить тексты первого экрана"), tone: "error" });
      });

    return () => controller.abort();
  }, [draft, failed, toast]);

  const retry = () => setFailed(false);

  const statistics = draft?.statistics ?? [];
  const canAddStatistic = statistics.length < MAX_STATISTICS;

  /** Изменить поля черновика. */
  function change(fields: Partial<HeroContent>) {
    setDraft((current) => current && { ...current, ...fields });
  }

  /** Обновляет показатель на выбранной позиции. */
  function changeStatistic(index: number, fields: Partial<HeroStatistic>) {
    const updated = statistics.map((item, position) =>
      position === index ? { ...item, ...fields } : item,
    );
    change({ statistics: updated });
  }

  /** Удаляет показатель из черновика. */
  function removeStatistic(index: number) {
    change({ statistics: statistics.filter((_, position) => position !== index) });
  }

  /** Добавляет показатель в конец списка. */
  function addStatistic() {
    if (canAddStatistic) change({ statistics: [...statistics, { value: "", label: "" }] });
  }

  /** Сохранить первый экран. */
  async function save() {
    if (!draft || saving) return;
    setSaving(true);

    try {
      setDraft(await saveHeroContent(draft));
      toast({ text: "Первый экран сохранён" });
    } catch (error) {
      toast({ text: errorMessage(error, "Не удалось сохранить первый экран"), tone: "error" });
    } finally {
      setSaving(false);
    }
  }

  return {
    fields: draft, failed, retry, saving, change, save,
    canAddStatistic, addStatistic, changeStatistic, removeStatistic,
  };
}
