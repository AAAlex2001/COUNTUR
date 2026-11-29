"use client";

import { useRouter } from "next/navigation";
import { useState } from "react";
import { deleteCollection, type AdminCollection } from "@/entities/collection";
import { ADMIN_COLLECTIONS_PATH } from "@/shared/lib/admin-paths";
import { errorMessage } from "@/shared/lib/errors";
import { useToast } from "@/shared/ui/toaster";

/** Удаление подборки через подтверждение. */
export const useCollectionActions = (collection: AdminCollection) => {
  const router = useRouter();
  const toast = useToast();
  const [pending, setPending] = useState(false);
  const [confirming, setConfirming] = useState(false);

  /** Удалить подборку после подтверждения и вернуться к списку. */
  const remove = async () => {
    if (pending) return;

    setConfirming(false);
    setPending(true);

    try {
      await deleteCollection(collection.id);
      toast({ text: "Подборка удалена" });
      router.replace(ADMIN_COLLECTIONS_PATH);
    } catch (failure) {
      toast({ text: errorMessage(failure, "Не удалось удалить подборку"), tone: "error" });
    } finally {
      setPending(false);
    }
  };

  const askRemove = () => setConfirming(true);
  const cancelRemove = () => setConfirming(false);

  return { pending, confirming, remove, askRemove, cancelRemove };
};
