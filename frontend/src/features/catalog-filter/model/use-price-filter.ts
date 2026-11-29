"use client";

import { useState } from "react";
import type { Range } from "@/shared/ui/range-slider";
import { useCatalogParams } from "./catalog-params";

/** Цена, которую покупатель двигает или набирает, пока не отпустил ползунок или не вышел из поля. */
type Draft = {
  source: string;
  range: Range;
  lowText?: string;
  highText?: string;
};

/** Число из поля цены в пределах от min до max. Пустое или нечисловое поле даёт fallback. */
const clampPrice = (text: string | null, fallback: number, min: number, max: number): number => {
  if (!text?.trim()) return fallback;

  const value = Number(text);
  if (Number.isNaN(value)) return fallback;

  return Math.max(min, Math.min(value, max));
};

/** Цена «от» и «до» каталога: черновик во время ввода, запись в адрес при завершении. */
export const usePriceFilter = (min: number, max: number) => {
  const { searchParams, update } = useCatalogParams();
  const from = searchParams.get("price_min");
  const to = searchParams.get("price_max");
  const savedLow = clampPrice(from, min, min, max);
  const savedHigh = clampPrice(to, max, savedLow, max);
  const [draft, setDraft] = useState<Draft | null>(null);

  // Черновик относится к конкретным границам каталога и цене в адресе. Если они сменились — сбросить его.
  const source = `${min}:${max}:${savedLow}:${savedHigh}`;
  if (draft && draft.source !== source) setDraft(null);

  const range: Range = draft ? draft.range : [savedLow, savedHigh];
  const [low, high] = range;

  /** Изменить цену «от», сохранив набранный текст до выхода из поля. */
  const changeLow = (value: string) => {
    const lowText = value.replace(/\D/g, "");
    const nextLow = clampPrice(lowText, min, min, high);

    setDraft({ source, lowText, range: [nextLow, high] });
  };

  /** Изменить цену «до», сохранив набранный текст до выхода из поля. */
  const changeHigh = (value: string) => {
    const highText = value.replace(/\D/g, "");
    const nextHigh = clampPrice(highText, max, low, max);

    setDraft({ source, highText, range: [low, nextHigh] });
  };

  /** Обновить предпросмотр при движении ручки ползунка. */
  const slide = (value: Range) => setDraft({ source, range: value });

  /** Записать выбранные границы в адрес. Границы каталога в адрес не пишутся. */
  const apply = () => {
    if (!draft) return;

    setDraft(null);

    const price_min = low > min ? String(low) : null;
    const price_max = high < max ? String(high) : null;

    if (price_min !== from || price_max !== to) update({ price_min, price_max });
  };

  return {
    low: draft?.lowText ?? String(low),
    high: draft?.highText ?? String(high),
    range,
    changeLow,
    changeHigh,
    slide,
    apply,
  };
};
