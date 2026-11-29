"use client";

import { useRouter } from "next/navigation";
import { useReducer } from "react";
import {
  createProduct,
  updateProduct,
  type AdminCategory,
  type AdminProduct,
  type ProductPayload,
} from "@/entities/product";
import { adminProductPath } from "@/shared/lib/admin-paths";
import { errorMessage, INVALID_FORM_MESSAGE } from "@/shared/lib/errors";
import { useToast } from "@/shared/ui/toaster";
import { productFields, productPayload } from "./product-fields";
import { formReducer } from "./reducer";
import type { ProductFields } from "./types";
import { useDraftImages } from "./use-draft-images";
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

  /** Сохранить изменения существующего товара. */
  const update = async (current: AdminProduct, payload: ProductPayload) => {
    dispatch({ type: "save/start" });

    try {
      onSaved(await updateProduct(current.id, payload));
      dispatch({ type: "save/success" });
      toast({ text: "Товар сохранён" });
    } catch (failure) {
      dispatch({ type: "save/error" });
      toast({ text: errorMessage(failure, "Не удалось сохранить товар"), tone: "error" });
    }
  };

  /** Загрузить выбранные фото нового товара и открыть его страницу. */
  const uploadImagesAndOpen = async (productId: number) => {
    try {
      await images.upload(productId);
      toast({ text: "Товар сохранён" });
      router.replace(adminProductPath(productId));
    } catch (failure) {
      const message = errorMessage(failure, "Не удалось загрузить фото");
      dispatch({ type: "save/error" });
      toast({ text: `Товар сохранён. ${message}. Оставшиеся фото можно отправить ещё раз.`, tone: "error" });
    }
  };

  /** Создать товар и отправить его фото. Повтор после ошибки фото обновляет уже созданный товар. */
  const create = async (payload: ProductPayload) => {
    dispatch({ type: "save/start" });

    try {
      const created =
        state.createdId === null
          ? await createProduct(payload)
          : await updateProduct(state.createdId, payload);
      dispatch({ type: "create/success", id: created.id });
      await uploadImagesAndOpen(created.id);
    } catch (failure) {
      dispatch({ type: "save/error" });
      toast({ text: errorMessage(failure, "Не удалось сохранить товар"), tone: "error" });
    }
  };

  /** Проверить поля и сохранить товар. Повторная отправка во время запроса ничего не делает. */
  const save = async () => {
    if (state.pending) return;

    const invalid = !category || Object.keys(validateProduct(fields, category)).length > 0;
    if (invalid) {
      dispatch({ type: "errors/show" });
      toast({ text: INVALID_FORM_MESSAGE, tone: "error" });
      return;
    }

    const payload = productPayload(fields, category);
    if (product) {
      await update(product, payload);
      return;
    }

    await create(payload);
  };

  return { state, category, errors, change, images, save };
};
