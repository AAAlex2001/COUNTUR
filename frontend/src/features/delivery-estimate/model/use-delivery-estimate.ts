"use client";

import { useReducer } from "react";
import { estimateDelivery } from "@/entities/delivery";
import { errorMessage } from "@/shared/lib/errors";
import { useToast } from "@/shared/ui/toaster";
import { INITIAL_ESTIMATE, estimateReducer } from "./reducer";
import type { EstimateFields } from "./types";
import { validateEstimate } from "./validate";

/** Расчёт тарифов доставки СДЭК по городу, индексу и размерам посылки. */
export const useDeliveryEstimate = () => {
  const toast = useToast();
  const [state, dispatch] = useReducer(estimateReducer, INITIAL_ESTIMATE);
  const { fields } = state;

  /** Изменить поля формы. */
  const change = (changes: Partial<EstimateFields>) => dispatch({ type: "fields/change", changes });

  /** Проверить параметры посылки и запросить тарифы СДЭК. */
  const calculate = async () => {
    if (state.pending) return;

    const error = validateEstimate(fields);

    if (error) {
      toast({ text: error, tone: "error" });

      return;
    }

    dispatch({ type: "estimate/start" });

    try {
      const tariffs = await estimateDelivery({
        city: fields.city.trim(),
        postal_code: fields.postalCode.trim(),
        weight: Number(fields.weight),
        length: Number(fields.length),
        width: Number(fields.width),
        height: Number(fields.height),
      });

      dispatch({ type: "estimate/success", tariffs });

      if (tariffs.length === 0) {
        toast({ text: "Для этой посылки тарифов нет", tone: "error" });

        return;
      }

      toast({ text: "Стоимость и сроки доставки рассчитаны" });
    } catch (failure) {
      dispatch({ type: "estimate/error" });
      toast({ text: errorMessage(failure, "Ошибка расчёта доставки"), tone: "error" });
    }
  };

  return { state, change, calculate };
};
