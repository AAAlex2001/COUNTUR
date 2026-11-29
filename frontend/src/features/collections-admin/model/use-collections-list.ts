"use client";

import { useEffect, useReducer } from "react";
import { fetchCollections } from "@/entities/collection";
import { INITIAL_LIST, listReducer } from "./reducer";

/** Список подборок админки. */
export const useCollectionsList = () => {
  const [state, dispatch] = useReducer(listReducer, INITIAL_LIST);

  useEffect(() => {
    let active = true;

    fetchCollections()
      .then((collections) => {
        if (active) dispatch({ type: "load/success", collections });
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
