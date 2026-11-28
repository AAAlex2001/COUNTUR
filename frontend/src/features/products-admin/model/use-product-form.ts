"use client";

import { useRouter } from "next/navigation";
import { useReducer } from "react";
import {
  createProduct,
  updateProduct,
  type AdminCategory,
  type AdminProduct,
} from "@/entities/product";
import { adminProductPath } from "@/shared/lib/admin-paths";
import { errorMessage, INVALID_FORM_MESSAGE } from "@/shared/lib/errors";
import { useToast } from "@/shared/ui/toaster";
import { productFields, productPayload } from "./product-fields";
import { useDraftImages } from "./use-draft-images";
import { formReducer } from "./reducers";
import type { ProductFields } from "./types";
import { validateProduct } from "./validate";

/** Форма товара: поля, фото нового товара и сохранение. */
export const useProductForm = (
  product: AdminProduct | null,
  categories: AdminCategory[],
  onSaved: (product: AdminProduct) => void,
) => {
  const router = useRouter();
  const toast = useToast();
  const images = useDraftImages();
  const [state, dispatch] = useReducer(formReducer, {
    fields: productFields(product, categories),
    createdId: null,
    pending: false,
    showErrors: false,
  });
  const { fields } = state;

  const category = categories.find((item) => String(item.id) === fields.categoryId);
  const errors = state.showErrors ? validateProduct(fields, category) : {};

  const change = (changes: Partial<ProductFields>) => dispatch({ type: "fields/change", changes });

  /** Сохранить товар. Новый товар создаётся, получает выбранные фото и открывается. */
  const save = async () => {
    if (!category || Object.keys(validateProduct(fields, category)).length) {
      dispatch({ type: "errors/show" });
      toast({ text: INVALID_FORM_MESSAGE, tone: "error" });
      return;
    }

    dispatch({ type: "save/start" });

    let saved: AdminProduct;
    try {
      const payload = productPayload(fields, category);
      const id = product?.id ?? state.createdId;
      saved = id === null ? await createProduct(payload) : await updateProduct(id, payload);
    } catch (failure) {
      toast({ text: errorMessage(failure, "Не удалось сохранить товар"), tone: "error" });
      dispatch({ type: "save/finish" });
      return;
    }

    if (product) {
      onSaved(saved);
      toast({ text: "Товар сохранён" });
      dispatch({ type: "save/finish" });
      return;
    }

    dispatch({ type: "product/created", id: saved.id });
    try {
      await images.upload(saved.id);
    } catch (failure) {
      const message = errorMessage(failure, "Не удалось загрузить фото");
      toast({ text: `Товар сохранён. ${message}. Оставшиеся фото можно отправить ещё раз.`, tone: "error" });
      dispatch({ type: "save/finish" });
      return;
    }

    toast({ text: "Товар сохранён" });
    router.replace(adminProductPath(saved.id));
  };

  return { state, category, errors, change, images, save };
};
