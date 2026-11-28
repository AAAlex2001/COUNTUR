"use client";

import { useEffect, useState } from "react";
import { fetchPromotion, savePromotion, uploadPromotionImage, type Promotion } from "@/entities/landing";
import { errorMessage } from "@/shared/lib/errors";
import { useToast } from "@/shared/ui/toaster";

/** Редактировать акцию магазина. */
export function usePromotion() {
  const [draft, setDraft] = useState<Promotion | null>(null);
  const [pending, setPending] = useState(false);
  const [failed, setFailed] = useState(false);
  const toast = useToast();

  useEffect(() => {
    if (draft || failed) return;
    const controller = new AbortController();

    fetchPromotion(controller.signal)
      .then((saved) => {
        if (!controller.signal.aborted) setDraft(saved);
      })
      .catch((error) => {
        if (controller.signal.aborted) return;
        setFailed(true);
        toast({ text: errorMessage(error, "Не удалось загрузить акцию"), tone: "error" });
      });

    return () => controller.abort();
  }, [draft, failed, toast]);

  const retry = () => setFailed(false);

  /** Изменить поля черновика. */
  function change(fields: Partial<Promotion>) {
    setDraft((current) => current && { ...current, ...fields });
  }

  /** Опубликовать акцию. */
  async function save() {
    if (!draft || pending) return;
    setPending(true);

    try {
      setDraft(await savePromotion(draft));
      toast({ text: draft.is_visible ? "Блок сохранён и показан на главной" : "Блок сохранён" });
    } catch (error) {
      toast({ text: errorMessage(error, "Не удалось сохранить блок"), tone: "error" });
    } finally {
      setPending(false);
    }
  }

  /** Заменить изображение акции. */
  async function uploadImage(files: File[]) {
    const file = files[0];
    if (!draft || !file || pending) return;
    setPending(true);

    try {
      const promotion = await uploadPromotionImage(file);
      change({ image_url: promotion.image_url });
      toast({ text: "Картинка обновлена" });
    } catch (error) {
      toast({ text: errorMessage(error, "Не удалось загрузить картинку"), tone: "error" });
    } finally {
      setPending(false);
    }
  }

  return { fields: draft, failed, retry, pending, change, save, uploadImage };
}
