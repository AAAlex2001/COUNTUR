"use client";

import { useEffect, useRef, useState } from "react";
import { uploadProductImage } from "@/entities/product";
import type { DraftImage } from "./types";

/** Фото нового товара до создания: очередь с превью, порядок и загрузка после создания. */
export const useDraftImages = () => {
  const [drafts, setDrafts] = useState<DraftImage[]>([]);
  const [hasUploadedImages, setHasUploadedImages] = useState(false);
  const previewUrls = useRef(new Set<string>());

  useEffect(() => {
    const urls = previewUrls.current;

    return () => {
      for (const url of urls) URL.revokeObjectURL(url);
    };
  }, []);

  /** Добавить выбранные файлы в конец очереди. */
  const add = (files: File[]) => {
    const images = files.map((file) => {
      const url = URL.createObjectURL(file);
      previewUrls.current.add(url);
      return { id: url, url, file };
    });

    setDrafts((current) => [...current, ...images]);
  };

  /** Поменять фото местами с соседним. */
  const move = (index: number, shift: number) => {
    const target = index + shift;
    if (!drafts[index] || !drafts[target]) return;

    const images = [...drafts];
    images[index] = drafts[target];
    images[target] = drafts[index];
    setDrafts(images);
  };

  /** Убрать фото из очереди и освободить его превью. */
  const discard = (image: DraftImage) => {
    previewUrls.current.delete(image.url);
    URL.revokeObjectURL(image.url);
    setDrafts((current) => current.filter((item) => item !== image));
  };

  /** Удалить фото из очереди по позиции. */
  const remove = (index: number) => discard(drafts[index]);

  /** Отправить фото по порядку. При ошибке в очереди остаются только незагруженные. */
  const upload = async (productId: number) => {
    for (const image of drafts) {
      await uploadProductImage(productId, image.file);
      setHasUploadedImages(true);
      discard(image);
    }
  };

  return { drafts, hasUploadedImages, add, move, remove, upload };
};
