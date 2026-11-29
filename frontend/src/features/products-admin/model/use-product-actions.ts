"use client";

import { useRouter } from "next/navigation";
import { useState } from "react";
import { deleteProduct, setProductStatus, type AdminProduct } from "@/entities/product";
import { ADMIN_PRODUCTS_PATH } from "@/shared/lib/admin-paths";
import { errorMessage } from "@/shared/lib/errors";
import { useToast } from "@/shared/ui/toaster";

/** Публикация товара и его удаление через подтверждение. */
export const useProductActions = (
  product: AdminProduct,
  onChange: (product: AdminProduct) => void,
) => {
  const router = useRouter();
  const toast = useToast();
  const [pending, setPending] = useState(false);
  const [confirming, setConfirming] = useState(false);
  const published = product.status === "published";

  /** Опубликовать товар или снять с публикации. */
  const togglePublication = async () => {
    if (pending) return;

    setPending(true);

    try {
      onChange(await setProductStatus(product.id, published ? "unpublished" : "published"));
      toast({ text: published ? "Товар снят с публикации" : "Товар опубликован" });
    } catch (failure) {
      toast({ text: errorMessage(failure, "Не удалось изменить публикацию"), tone: "error" });
    } finally {
      setPending(false);
    }
  };

  /** Удалить товар после подтверждения и вернуться к списку. */
  const remove = async () => {
    if (pending) return;

    setConfirming(false);
    setPending(true);

    try {
      await deleteProduct(product.id);
      toast({ text: "Товар удалён" });
      router.replace(ADMIN_PRODUCTS_PATH);
    } catch (failure) {
      toast({ text: errorMessage(failure, "Не удалось удалить товар"), tone: "error" });
    } finally {
      setPending(false);
    }
  };

  const askRemove = () => setConfirming(true);
  const cancelRemove = () => setConfirming(false);

  return { pending, confirming, published, togglePublication, remove, askRemove, cancelRemove };
};
