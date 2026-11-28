"use client";

import { useEffect, useRef, useState } from "react";
import { uploadProductImage } from "@/entities/product";
import type { DraftImage } from "./types";

/** Управлять фотографиями нового товара. */
export function useDraftImages() {
  const [drafts, setDrafts] = useState<DraftImage[]>([]);
  const urls = useRef(new Set<string>());
  const [hasUploadedImages, setHasUploadedImages] = useState(false);

  useEffect(() => {
    const previews = urls.current;
    return () => {
      for (const url of previews) URL.revokeObjectURL(url);
    };
  }, []);

  /** Добавить выбранные изображения. */
  function add(files: File[]) {
    const images = files.map((file) => {
      const url = URL.createObjectURL(file);
      urls.current.add(url);
      return { id: url, url, file };
    });

    setDrafts((current) => [...current, ...images]);
  }

  /** Переставить изображение. */
  function move(index: number, shift: number) {
    setDrafts((current) => {
      const target = index + shift;
      if (!current[index] || !current[target]) return current;

      const images = [...current];
      images[index] = current[target];
      images[target] = current[index];
      return images;
    });
  }

  function discard(image: DraftImage) {
    urls.current.delete(image.url);
    URL.revokeObjectURL(image.url);
    setDrafts((current) => current.filter((item) => item !== image));
  }

  /** Удалить выбранное изображение. */
  function remove(index: number) {
    const image = drafts[index];
    if (image) discard(image);
  }

  /** Отправить фото по порядку, оставляя в очереди только незагруженные. */
  async function upload(productId: number) {
    for (const image of drafts) {
      await uploadProductImage(productId, image.file);
      setHasUploadedImages(true);
      discard(image);
    }
  }

  return { drafts, add, move, remove, upload, hasUploadedImages };
}
