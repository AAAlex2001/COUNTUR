"use client";

import { useEffect, useReducer } from "react";
import { fetchHeroContent, saveHeroContent, type HeroStatistic, type HeroContent } from "@/entities/landing";
import { errorMessage } from "@/shared/lib/errors";
import { useToast } from "@/shared/ui/toaster";
import { heroContentReducer, INITIAL_HERO_CONTENT } from "./reducer";

const MAX_STATISTICS = 8;

/** Редактировать тексты и показатели первого экрана. */
export const useHeroContent = () => {
  const toast = useToast();
  const [state, dispatch] = useReducer(heroContentReducer, INITIAL_HERO_CONTENT);
  const { status, content, saving } = state;
  const statistics = content?.statistics ?? [];
  const canAddStatistic = statistics.length < MAX_STATISTICS;

  useEffect(() => {
    if (status !== "loading") return;
    const controller = new AbortController();

    fetchHeroContent(controller.signal)
      .then((saved) => {
        if (!controller.signal.aborted) dispatch({ type: "load/success", content: saved });
      })
      .catch(() => {
        if (!controller.signal.aborted) dispatch({ type: "load/error" });
      });

    return () => controller.abort();
  }, [status]);

  const retry = () => dispatch({ type: "load/start" });

  const change = (changes: Partial<HeroContent>) => dispatch({ type: "fields/change", changes });

  /** Изменить показатель на выбранной позиции. */
  const changeStatistic = (index: number, fields: Partial<HeroStatistic>) =>
    change({
      statistics: statistics.map((item, position) => (position === index ? { ...item, ...fields } : item)),
    });

  /** Удалить показатель из черновика. */
  const removeStatistic = (index: number) =>
    change({ statistics: statistics.filter((_, position) => position !== index) });

  /** Добавить пустой показатель в конец списка. */
  const addStatistic = () => {
    if (!canAddStatistic) return;

    change({ statistics: [...statistics, { value: "", label: "" }] });
  };

  /** Сохранить первый экран. Повторная отправка во время запроса ничего не делает. */
  const save = async () => {
    if (!content || saving) return;

    dispatch({ type: "save/start" });

    try {
      dispatch({ type: "save/success", content: await saveHeroContent(content) });
      toast({ text: "Первый экран сохранён" });
    } catch (failure) {
      dispatch({ type: "save/error" });
      toast({ text: errorMessage(failure, "Не удалось сохранить первый экран"), tone: "error" });
    }
  };

  return {
    fields: content,
    failed: status === "failed",
    saving,
    canAddStatistic,
    retry,
    change,
    changeStatistic,
    removeStatistic,
    addStatistic,
    save,
  };
};
