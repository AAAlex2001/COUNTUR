"use client";

import { useEffect, useReducer } from "react";
import { fetchDocuments } from "@/entities/document";
import { INITIAL_LIST, listReducer } from "./reducer";

/** Список документов магазина в админке. */
export const useDocumentsList = () => {
  const [state, dispatch] = useReducer(listReducer, INITIAL_LIST);

  useEffect(() => {
    let active = true;

    fetchDocuments()
      .then((documents) => {
        if (active) dispatch({ type: "load/success", documents });
      })
      .catch(() => {
        if (active) dispatch({ type: "load/error" });
      });

    return () => {
      active = false;
    };
  }, []);

  return state;
};
