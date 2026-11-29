"use client";

import { useRouter } from "next/navigation";
import { useReducer } from "react";
import { createCollection, updateCollection, type AdminCollection } from "@/entities/collection";
import type { ProductCardData } from "@/entities/product";
import { adminCollectionPath } from "@/shared/lib/admin-paths";
import { errorMessage, INVALID_FORM_MESSAGE } from "@/shared/lib/errors";
import { useToast } from "@/shared/ui/toaster";
import { collectionFields, collectionPayload } from "./collection-fields";
import { formReducer } from "./reducer";
import type { CollectionFields } from "./types";
import { validateCollection } from "./validate";

/** Форма подборки: поля, состав и сохранение. */
export const useCollectionForm = (
  collection: AdminCollection | null,
  onSaved: (collection: AdminCollection) => void,
) => {
  const router = useRouter();
  const toast = useToast();
  const [state, dispatch] = useReducer(formReducer, {
    fields: collectionFields(collection),
    pending: false,
    showErrors: false,
  });
  const { fields } = state;
  const errors = state.showErrors ? validateCollection(fields) : {};

  const change = (changes: Partial<CollectionFields>) =>
    dispatch({ type: "fields/change", changes });

  /** Добавить товар в состав. Уже добавленный товар не повторяется. */
  const addProduct = (product: ProductCardData) => {
    if (fields.products.some((item) => item.id === product.id)) return;

    change({ products: [...fields.products, product] });
  };

  const removeProduct = (productId: number) =>
    change({ products: fields.products.filter((product) => product.id !== productId) });

  /** Сохранить изменения существующей подборки. */
  const update = async (current: AdminCollection) => {
    dispatch({ type: "save/start" });

    try {
      onSaved(await updateCollection(current.id, collectionPayload(fields)));
      dispatch({ type: "save/success" });
      toast({ text: "Подборка сохранена" });
    } catch (failure) {
      dispatch({ type: "save/error" });
      toast({ text: errorMessage(failure, "Не удалось сохранить подборку"), tone: "error" });
    }
  };

  /** Создать подборку и открыть её на редактирование. */
  const create = async () => {
    dispatch({ type: "save/start" });

    try {
      const created = await createCollection(collectionPayload(fields));
      toast({ text: "Подборка создана" });
      router.replace(adminCollectionPath(created.id));
    } catch (failure) {
      dispatch({ type: "save/error" });
      toast({ text: errorMessage(failure, "Не удалось сохранить подборку"), tone: "error" });
    }
  };

  /** Проверить поля и сохранить подборку. Повторная отправка во время запроса ничего не делает. */
  const save = async () => {
    if (state.pending) return;

    const invalid = Object.keys(validateCollection(fields)).length > 0;
    if (invalid) {
      dispatch({ type: "errors/show" });
      toast({ text: INVALID_FORM_MESSAGE, tone: "error" });
      return;
    }

    if (collection) {
      await update(collection);
      return;
    }

    await create();
  };

  return { state, errors, change, addProduct, removeProduct, save };
};
