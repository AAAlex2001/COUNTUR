"use client";

import type { Dispatch } from "react";
import { updateReview, type AdminReview, type ReviewChanges } from "@/entities/product";
import { errorMessage } from "@/shared/lib/errors";
import { useToast } from "@/shared/ui/toaster";
import type { ReviewFields, ReviewsAction } from "./types";

/** Редактирует отзыв и меняет его видимость на сайте. */
export function useReviewEditor(editingId: number | null, fields: ReviewFields, dispatch: Dispatch<ReviewsAction>) {
  const toast = useToast();

  /** Отправить изменения отзыва и показать уведомление. */
  const update = async (id: number, changes: ReviewChanges, success: string) => {
    dispatch({ type: "request/start" });

    try {
      dispatch({ type: "review/updated", review: await updateReview(id, changes) });
      toast({ text: success });
    } catch (failure) {
      dispatch({ type: "request/error" });
      toast({ text: errorMessage(failure, "Не удалось изменить отзыв"), tone: "error" });
    }
  };

  const togglePublished = (review: AdminReview) =>
    update(
      review.id,
      { is_published: !review.is_published },
      review.is_published ? "Отзыв скрыт" : "Отзыв показан на сайте",
    );

  const openEdit = (review: AdminReview) => dispatch({ type: "edit/open", review });
  const closeEdit = () => dispatch({ type: "edit/close" });

  const changeFields = (changes: Partial<ReviewFields>) =>
    dispatch({ type: "fields/change", changes });

  /** Сохранить правки отзыва, открытого в окне редактирования. */
  const saveEdit = async () => {
    if (editingId === null) return;

    await update(
      editingId,
      {
        author_name: fields.author.trim(),
        rating: Number(fields.rating),
        text: fields.text.trim(),
      },
      "Отзыв сохранён",
    );
  };

  return { togglePublished, openEdit, closeEdit, changeFields, saveEdit };
}
