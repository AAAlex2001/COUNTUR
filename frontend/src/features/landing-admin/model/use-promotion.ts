"use client";

import { useEffect, useReducer } from "react";
import { fetchPromotion, savePromotion, uploadPromotionImage, type Promotion } from "@/entities/landing";
import { errorMessage } from "@/shared/lib/errors";
import { useToast } from "@/shared/ui/toaster";
import { INITIAL_PROMOTION, promotionReducer } from "./reducer";

/** Редактировать рекламный блок главной: поля, картинка и сохранение. */
export const usePromotion = () => {
  const toast = useToast();
  const [state, dispatch] = useReducer(promotionReducer, INITIAL_PROMOTION);
  const { status, promotion, pending } = state;

  useEffect(() => {
    if (status !== "loading") return;
    const controller = new AbortController();

    fetchPromotion(controller.signal)
      .then((saved) => {
        if (!controller.signal.aborted) dispatch({ type: "load/success", promotion: saved });
      })
      .catch(() => {
        if (!controller.signal.aborted) dispatch({ type: "load/error" });
      });

    return () => controller.abort();
  }, [status]);

  const retry = () => dispatch({ type: "load/start" });

  const change = (changes: Partial<Promotion>) => dispatch({ type: "fields/change", changes });

  /** Сохранить блок. Повторная отправка во время запроса ничего не делает. */
  const save = async () => {
    if (!promotion || pending) return;

    dispatch({ type: "save/start" });

    try {
      dispatch({ type: "save/success", promotion: await savePromotion(promotion) });
      toast({ text: promotion.is_visible ? "Блок сохранён и показан на главной" : "Блок сохранён" });
    } catch (failure) {
      dispatch({ type: "save/error" });
      toast({ text: errorMessage(failure, "Не удалось сохранить блок"), tone: "error" });
    }
  };

  /** Заменить картинку блока первым выбранным файлом. Несохранённые поля формы остаются как были. */
  const uploadImage = async (files: File[]) => {
    const file = files[0];
    if (!promotion || !file || pending) return;

    dispatch({ type: "upload/start" });

    try {
      const uploaded = await uploadPromotionImage(file);
      dispatch({ type: "upload/success", imageUrl: uploaded.image_url });
      toast({ text: "Картинка обновлена" });
    } catch (failure) {
      dispatch({ type: "upload/error" });
      toast({ text: errorMessage(failure, "Не удалось загрузить картинку"), tone: "error" });
    }
  };

  return { fields: promotion, failed: status === "failed", pending, retry, change, save, uploadImage };
};
