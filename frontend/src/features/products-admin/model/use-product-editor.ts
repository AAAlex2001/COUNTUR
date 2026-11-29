"use client";

import { useEffect, useReducer } from "react";
import {
  fetchAdminBrands,
  fetchAdminCategories,
  fetchAdminProduct,
  type AdminCategory,
  type AdminProduct,
} from "@/entities/product";
import { editorReducer, INITIAL_EDITOR } from "./reducer";

/** Данные страницы товара: категории, бренды и сам товар. Без productId — новый товар. */
export const useProductEditor = (productId?: number) => {
  const [state, dispatch] = useReducer(editorReducer, INITIAL_EDITOR);

  useEffect(() => {
    let active = true;

    Promise.all([
      fetchAdminCategories(),
      fetchAdminBrands(),
      productId ? fetchAdminProduct(productId) : null,
    ])
      .then(([categories, brands, product]) => {
        if (active) dispatch({ type: "load/success", categories, brands, product });
      })
      .catch(() => {
        if (active) dispatch({ type: "load/error" });
      });

    return () => {
      active = false;
    };
  }, [productId]);

  /** Заменить товар после сохранения. Новый бренд товара добавить в подсказки формы. */
  const changeProduct = (product: AdminProduct) => {
    const { brand } = product;
    const isNewBrand = brand !== null && !state.brands.some((item) => item.id === brand.id);

    dispatch({ type: "product/change", product });
    if (isNewBrand) dispatch({ type: "brand/add", brand });
  };

  const changeCategory = (category: AdminCategory) =>
    dispatch({ type: "category/change", category });

  return { state, changeProduct, changeCategory };
};
