"use client";

import type { Dispatch } from "react";
import { updateReview, type AdminReview, type ReviewChanges } from "@/entities/product";
import { errorMessage } from "@/shared/lib/errors";
import { useToast } from "@/shared/ui/toaster";
import type { ReviewFields, ReviewsAction, ReviewsState } from "./types";

/** Правка отзыва на месте и смена его видимости на сайте. Состояние живёт в useAdminReviews. */
export const useReviewEditor = (state: ReviewsState, dispatch: Dispatch<ReviewsAction>) => {
  const toast = useToast();

  /** Отправить изменения отзыва и показать уведомление. */
  const update = async (id: number, changes: ReviewChanges, success: string) => {
    if (state.pending) return;

    dispatch({ type: "update/start" });

    try {
      dispatch({ type: "update/success", review: await updateReview(id, changes) });
      toast({ text: success });
    } catch (failure) {
      dispatch({ type: "update/error" });
      toast({ text: errorMessage(failure, "Не удалось изменить отзыв"), tone: "error" });
    }
  };

  /** Скрыть отзыв с сайта или показать снова. */
  const togglePublished = (review: AdminReview) => {
    const success = review.is_published ? "Отзыв скрыт" : "Отзыв показан на сайте";

    return update(review.id, { is_published: !review.is_published }, success);
  };

  const openEdit = (review: AdminReview) => dispatch({ type: "edit/open", review });
  const closeEdit = () => dispatch({ type: "edit/close" });

  const changeFields = (changes: Partial<ReviewFields>) =>
    dispatch({ type: "fields/change", changes });

  /** Сохранить правки отзыва, открытого в форме редактирования. */
  const saveEdit = async () => {
    if (state.editingId === null) return;

    const changes = {
      author_name: state.fields.author.trim(),
      rating: Number(state.fields.rating),
      text: state.fields.text.trim(),
    };

    await update(state.editingId, changes, "Отзыв сохранён");
  };

  return { togglePublished, openEdit, closeEdit, changeFields, saveEdit };
};
