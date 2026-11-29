"use client";

import { useReducer } from "react";
import { createAttribute, type AdminCategory, type AttributePayload } from "@/entities/product";
import { errorMessage, INVALID_FORM_MESSAGE } from "@/shared/lib/errors";
import { useToast } from "@/shared/ui/toaster";
import { attributeReducer, INITIAL_ATTRIBUTE } from "./reducer";
import { validateAttribute } from "./validate";

/** Новый параметр характеристик категории: группа, название и сохранение. */
export const useAttributeForm = (
  category: AdminCategory,
  onSaved: (category: AdminCategory) => void,
) => {
  const toast = useToast();
  const [state, dispatch] = useReducer(attributeReducer, INITIAL_ATTRIBUTE);
  const errors = state.showErrors ? validateAttribute(state.fields) : {};

  const change = (changes: Partial<AttributePayload>) =>
    dispatch({ type: "fields/change", changes });

  /** Добавить параметр в категорию, название очистить для следующего. */
  const save = async () => {
    if (state.pending) return;

    const invalid = Object.keys(validateAttribute(state.fields)).length > 0;
    if (invalid) {
      dispatch({ type: "errors/show" });
      toast({ text: INVALID_FORM_MESSAGE, tone: "error" });
      return;
    }

    const group = state.fields.group.trim();
    const name = state.fields.name.trim();

    dispatch({ type: "save/start" });

    try {
      onSaved(await createAttribute(category.id, { group, name }));
      dispatch({ type: "save/success" });
      toast({ text: `Параметр «${name}» добавлен` });
    } catch (failure) {
      dispatch({ type: "save/error" });
      toast({ text: errorMessage(failure, "Не удалось добавить параметр"), tone: "error" });
    }
  };

  return { state, errors, change, save };
};
