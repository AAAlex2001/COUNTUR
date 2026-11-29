"use client";

import { useEffect, useReducer } from "react";
import { fetchDocument, updateDocument, type DocumentFields } from "@/entities/document";
import { errorMessage } from "@/shared/lib/errors";
import { useToast } from "@/shared/ui/toaster";
import { editorReducer, INITIAL_EDITOR } from "./reducer";

/** Редактирование документа: загрузка, поля и сохранение новой редакции. */
export const useDocumentEditor = (slug: string) => {
  const toast = useToast();
  const [state, dispatch] = useReducer(editorReducer, INITIAL_EDITOR);

  useEffect(() => {
    let active = true;

    fetchDocument(slug)
      .then((document) => {
        if (active) dispatch({ type: "load/success", document });
      })
      .catch(() => {
        if (active) dispatch({ type: "load/error" });
      });

    return () => {
      active = false;
    };
  }, [slug]);

  const change = (changes: Partial<DocumentFields>) =>
    dispatch({ type: "fields/change", changes });

  /** Сохранить новую редакцию. Повторная отправка во время запроса ничего не делает. */
  const save = async () => {
    if (state.pending) return;

    if (state.fields.title.trim().length < 2) {
      toast({ text: "Укажите название документа", tone: "error" });
      return;
    }

    dispatch({ type: "save/start" });

    try {
      dispatch({ type: "save/success", document: await updateDocument(slug, state.fields) });
      toast({ text: "Документ сохранён" });
    } catch (failure) {
      dispatch({ type: "save/error" });
      toast({ text: errorMessage(failure, "Не удалось сохранить документ"), tone: "error" });
    }
  };

  return { state, change, save };
};
