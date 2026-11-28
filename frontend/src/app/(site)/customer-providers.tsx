"use client";

import type { ReactNode } from "react";
import { CartProvider, type Cart } from "@/entities/cart";
import { FavoritesProvider } from "@/entities/favorite";
import type { ProductCardData } from "@/entities/product";
import { StockSubscriptionsProvider } from "@/entities/stock-subscription";
import { useUser } from "@/entities/user";

type CustomerProvidersProps = {
  cart: Cart | null;
  favorites: ProductCardData[] | null;
  children: ReactNode;
};

/** Подключить данные покупателя. */
export function CustomerProviders({ cart, favorites, children }: CustomerProvidersProps) {
  const { user, sessionSignal } = useUser();
  const signedIn = Boolean(user);

  return (
    <CartProvider
      initialCart={cart}
      signedIn={signedIn}
      session={sessionSignal}
    >
      <FavoritesProvider
        initialProducts={favorites}
        signedIn={signedIn}
        session={sessionSignal}
      >
        <StockSubscriptionsProvider signedIn={signedIn} session={sessionSignal}>
          {children}
        </StockSubscriptionsProvider>
      </FavoritesProvider>
    </CartProvider>
  );
}
