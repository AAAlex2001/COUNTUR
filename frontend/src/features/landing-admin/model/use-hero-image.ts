"use client";

import { useEffect, useState } from "react";
import { deleteHeroImage, fetchHero, uploadHeroImage, type Hero } from "@/entities/landing";
import { errorMessage } from "@/shared/lib/errors";
import { useToast } from "@/shared/ui/toaster";

/** Редактировать картинку первого экрана. */
export function useHeroImage() {
  const [draft, setDraft] = useState<Hero | null>(null);
  const [pending, setPending] = useState(false);
  const [confirming, setConfirming] = useState(false);
  const [failed, setFailed] = useState(false);
  const toast = useToast();

  useEffect(() => {
    if (draft || failed) return;
    const controller = new AbortController();

    fetchHero(controller.signal)
      .then((saved) => {
        if (!controller.signal.aborted) setDraft(saved);
      })
      .catch((error) => {
        if (controller.signal.aborted) return;
        setFailed(true);
        toast({ text: errorMessage(error, "Не удалось загрузить картинку"), tone: "error" });
      });

    return () => controller.abort();
  }, [draft, failed, toast]);

  const retry = () => setFailed(false);

  /** Заменить картинку. */
  async function upload(files: File[]) {
    const file = files[0];
    if (!draft || !file || pending) return;
    setPending(true);

    try {
      setDraft(await uploadHeroImage(file));
      toast({ text: "Картинка обновлена" });
    } catch (error) {
      toast({ text: errorMessage(error, "Не удалось загрузить картинку"), tone: "error" });
    } finally {
      setPending(false);
    }
  }

  /** Закрывает подтверждение до начала удаления. */
  function cancelDelete() {
    if (!pending) setConfirming(false);
  }

  /** Открывает подтверждение удаления. */
  function askDelete() {
    setConfirming(true);
  }

  /** Удаляет картинку после подтверждения. */
  async function remove() {
    if (!confirming || !draft?.image_url || pending) return;
    setPending(true);

    try {
      setDraft(await deleteHeroImage());
      setConfirming(false);
      toast({ text: "Картинка удалена" });
    } catch (error) {
      toast({ text: errorMessage(error, "Не удалось удалить картинку"), tone: "error" });
    } finally {
      setPending(false);
    }
  }

  return { hero: draft, pending, failed, retry, upload, confirming, askDelete, cancelDelete, remove };
}
