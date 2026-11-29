"use client";

import { useEffect, useReducer } from "react";
import { deleteHeroImage, fetchHero, uploadHeroImage } from "@/entities/landing";
import { errorMessage } from "@/shared/lib/errors";
import { useToast } from "@/shared/ui/toaster";
import { heroImageReducer, INITIAL_HERO_IMAGE } from "./reducer";

/** Редактировать картинку первого экрана: загрузка новой и удаление через подтверждение. */
export const useHeroImage = () => {
  const toast = useToast();
  const [state, dispatch] = useReducer(heroImageReducer, INITIAL_HERO_IMAGE);
  const { status, hero, pending, confirming } = state;

  useEffect(() => {
    if (status !== "loading") return;
    const controller = new AbortController();

    fetchHero(controller.signal)
      .then((saved) => {
        if (!controller.signal.aborted) dispatch({ type: "load/success", hero: saved });
      })
      .catch(() => {
        if (!controller.signal.aborted) dispatch({ type: "load/error" });
      });

    return () => controller.abort();
  }, [status]);

  const retry = () => dispatch({ type: "load/start" });

  /** Заменить картинку первым выбранным файлом. */
  const upload = async (files: File[]) => {
    const file = files[0];
    if (!hero || !file || pending) return;

    dispatch({ type: "upload/start" });

    try {
      dispatch({ type: "upload/success", hero: await uploadHeroImage(file) });
      toast({ text: "Картинка обновлена" });
    } catch (failure) {
      dispatch({ type: "upload/error" });
      toast({ text: errorMessage(failure, "Не удалось загрузить картинку"), tone: "error" });
    }
  };

  const askRemove = () => dispatch({ type: "remove/ask" });

  /** Закрыть подтверждение. Во время удаления окно не закрывается. */
  const cancelRemove = () => {
    if (pending) return;

    dispatch({ type: "remove/cancel" });
  };

  /** Удалить картинку после подтверждения. При ошибке окно остаётся открытым для повтора. */
  const remove = async () => {
    if (!confirming || !hero?.image_url || pending) return;

    dispatch({ type: "remove/start" });

    try {
      dispatch({ type: "remove/success", hero: await deleteHeroImage() });
      toast({ text: "Картинка удалена" });
    } catch (failure) {
      dispatch({ type: "remove/error" });
      toast({ text: errorMessage(failure, "Не удалось удалить картинку"), tone: "error" });
    }
  };

  return {
    hero,
    pending,
    confirming,
    failed: status === "failed",
    retry,
    upload,
    askRemove,
    cancelRemove,
    remove,
  };
};
