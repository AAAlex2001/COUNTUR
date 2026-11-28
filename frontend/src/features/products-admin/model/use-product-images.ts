"use client";

import { useState } from "react";
import {
  deleteProductImage,
  reorderProductImages,
  uploadProductImage,
  type AdminProduct,
} from "@/entities/product";
import { errorMessage } from "@/shared/lib/errors";
import { useToast } from "@/shared/ui/toaster";

/** Фото существующего товара: загрузка, порядок и удаление. */
export const useProductImages = (
  product: AdminProduct,
  onChange: (product: AdminProduct) => void,
) => {
  const toast = useToast();
  const [pending, setPending] = useState(false);

  /** Выполнить запрос, который возвращает обновлённый товар, и показать уведомление. */
  const send = async (request: () => Promise<AdminProduct>, success: string) => {
    setPending(true);

    try {
      onChange(await request());
      toast({ text: success });
    } catch (failure) {
      toast({ text: errorMessage(failure, "Не удалось изменить фото"), tone: "error" });
    } finally {
      setPending(false);
    }
  };

  const upload = async (files: File[]) => {
    for (const file of files) {
      await send(() => uploadProductImage(product.id, file), "Фото загружено");
    }
  };

  const move = (index: number, shift: number) => {
    const target = index + shift;
    if (!product.images[index] || !product.images[target]) return;

    const ids = product.images.map((image) => image.id);
    ids[index] = product.images[target].id;
    ids[target] = product.images[index].id;

    return send(() => reorderProductImages(product.id, ids), "Порядок изменён");
  };

  const remove = (index: number) =>
    send(() => deleteProductImage(product.id, product.images[index].id), "Фото удалено");

  return { pending, upload, move, remove };
};
