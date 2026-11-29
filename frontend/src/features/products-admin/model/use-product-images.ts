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

  /** Загрузить выбранные фото по одному. */
  const upload = async (files: File[]) => {
    if (pending) return;

    for (const file of files) {
      await send(() => uploadProductImage(product.id, file), "Фото загружено");
    }
  };

  /** Поменять фото местами с соседним и сохранить порядок. */
  const move = async (index: number, shift: number) => {
    const target = index + shift;
    if (pending || !product.images[index] || !product.images[target]) return;

    const ids = product.images.map((image) => image.id);
    ids[index] = product.images[target].id;
    ids[target] = product.images[index].id;

    await send(() => reorderProductImages(product.id, ids), "Порядок изменён");
  };

  /** Удалить фото товара. */
  const remove = async (index: number) => {
    if (pending) return;

    await send(() => deleteProductImage(product.id, product.images[index].id), "Фото удалено");
  };

  return { pending, upload, move, remove };
};
