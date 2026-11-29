"use client";

import { createContext, useContext, type ReactNode } from "react";
import type { ProductCardData } from "@/entities/product";
import { usePendingItems } from "@/shared/lib/use-pending-items";
import { addFavorite, removeFavorite } from "../api/favorites";
import { useFavoriteProducts } from "./use-favorite-products";

/** Избранное и действия с ним, которые раздаёт FavoritesProvider. */
type FavoritesValue = {
  products: ProductCardData[];
  ids: number[];
  loaded: boolean;
  error: boolean;
  savingIds: number[];
  saveFavorite: (product: ProductCardData, active: boolean) => Promise<boolean>;
  reload: () => void;
};

const FavoritesContext = createContext<FavoritesValue | null>(null);

type FavoritesProviderProps = {
  signedIn: boolean;
  session: AbortSignal;
  initialProducts: ProductCardData[] | null;
  children: ReactNode;
};

/** Хранит товары избранного: с сервера приходят готовыми, после смены аккаунта перечитываются. */
export const FavoritesProvider = ({ signedIn, session, initialProducts, children }: FavoritesProviderProps) => {
  const { products, loaded, error, updateProduct, reload } = useFavoriteProducts(signedIn, session, initialProducts);
  const { savingIds, start, finish } = usePendingItems(session);

  /** Сохранить выбор и обновить все кнопки этого товара. */
  async function saveFavorite(product: ProductCardData, active: boolean) {
    if (!signedIn || session.aborted) return false;
    if (!start(product.id)) return false;

    try {
      if (active) await addFavorite(product.id, session);
      else await removeFavorite(product.id, session);

      if (session.aborted) return false;
      updateProduct(product, active);
      return true;
    } finally {
      finish(product.id);
    }
  }

  const value: FavoritesValue = {
    products,
    ids: products.map((product) => product.id),
    loaded,
    error,
    savingIds,
    saveFavorite,
    reload,
  };

  return <FavoritesContext.Provider value={value}>{children}</FavoritesContext.Provider>;
};

/** Избранное покупателя из FavoritesProvider и сохранение выбора. */
export const useFavorites = (): FavoritesValue => {
  const value = useContext(FavoritesContext);

  if (!value) {
    throw new Error("useFavorites можно вызывать только внутри FavoritesProvider");
  }

  return value;
};
