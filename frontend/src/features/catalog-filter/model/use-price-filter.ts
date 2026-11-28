"use client";

import { useState } from "react";
import type { Range } from "@/shared/ui/range-slider";
import { useCatalogParams } from "./catalog-params";

type Draft = {
  range: Range;
  source: string;
  lowText?: string;
  highText?: string;
};

/** Ограничить цену доступным диапазоном. Для пустого поля взять границу каталога. */
function price(text: string | null, fallback: number, min: number, max: number) {
  if (!text?.trim()) return fallback;

  const value = Number(text);
  if (Number.isNaN(value)) return fallback;

  return Math.max(min, Math.min(value, max));
}

/** Сохранить текст во время ввода и применить допустимые границы при завершении. */
export function usePriceFilter(min: number, max: number) {
  const { searchParams, update } = useCatalogParams();
  const from = searchParams.get("price_min");
  const to = searchParams.get("price_max");
  const low = price(from, min, min, max);
  const high = price(to, max, low, max);
  const source = `${min}:${max}:${low}:${high}`;
  const [draft, setDraft] = useState<Draft | null>(null);

  if (draft && draft.source !== source) setDraft(null);

  const range: Range = draft?.range ?? [low, high];

  /** Изменить цену «от», сохранив набранный текст до выхода из поля. */
  function changeLow(value: string) {
    const lowText = value.replace(/\D/g, "");
    const low = price(lowText, min, min, range[1]);
    setDraft({ source, lowText, range: [low, range[1]] });
  }

  /** Изменить цену «до». */
  function changeHigh(value: string) {
    const highText = value.replace(/\D/g, "");
    const high = price(highText, max, range[0], max);
    setDraft({ source, highText, range: [range[0], high] });
  }

  /** Записать выбранные границы в адрес, опустив значения по умолчанию. */
  function apply() {
    if (!draft) return;

    setDraft(null);

    const price_min = range[0] > min ? String(range[0]) : null;
    const price_max = range[1] < max ? String(range[1]) : null;

    if (price_min !== from || price_max !== to) update({ price_min, price_max });
  }

  /** Обновить предпросмотр при движении ручки ползунка. */
  function slide(value: Range) {
    setDraft({ source, range: value });
  }

  return {
    low: draft?.lowText ?? String(range[0]),
    high: draft?.highText ?? String(range[1]),
    range,
    changeLow,
    changeHigh,
    apply,
    slide,
  };
}
