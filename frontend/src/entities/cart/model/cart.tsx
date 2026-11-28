"use client";

import { createContext, useContext, useRef, type ReactNode } from "react";
import { addCartItem, removeCartItem, setCartItemQuantity } from "../api/cart";
import type { Cart } from "./types";
import { useCartContents } from "./use-cart-contents";

type CartValue = {
  cart: Cart;
  loaded: boolean;
  error: boolean;
  addItem: (productId: number, quantity: number) => Promise<boolean>;
  setQuantity: (productId: number, quantity: number) => Promise<boolean>;
  removeItem: (productId: number) => Promise<boolean>;
};

const CartContext = createContext<CartValue | null>(null);

type CartProviderProps = {
  signedIn: boolean;
  session: AbortSignal;
  initialCart: Cart | null;
  children: ReactNode;
};

/** Хранит корзину покупателя: с сервера приходит готовой, после смены аккаунта перечитывается. */
export const CartProvider = ({ signedIn, session, initialCart, children }: CartProviderProps) => {
  const { cart, loaded, error, replaceCart } = useCartContents(signedIn, session, initialCart);
  const queue = useRef({ session, lastChange: Promise.resolve(false) });

  /** Сохранить изменения корзины в порядке кликов покупателя. */
  function changeCart(request: () => Promise<Cart>) {
    const previous = queue.current.session === session ? queue.current.lastChange : Promise.resolve(false);
    const change = previous.then(async () => {
      if (!signedIn || session.aborted) return false;

      const updated = await request();
      if (session.aborted) return false;

      replaceCart(updated);
      return true;
    });

    queue.current = { session, lastChange: change.catch(() => false) };
    return change;
  }

  const value: CartValue = {
    cart,
    loaded,
    error,
    addItem: (id, quantity) => changeCart(() => addCartItem(id, quantity, session)),
    setQuantity: (id, quantity) => changeCart(() => setCartItemQuantity(id, quantity, session)),
    removeItem: (id) => changeCart(() => removeCartItem(id, session)),
  };

  return <CartContext.Provider value={value}>{children}</CartContext.Provider>;
};

/** Получить корзину покупателя и действия с её содержимым. */
export const useCart = (): CartValue => {
  const value = useContext(CartContext);

  if (!value) {
    throw new Error("useCart можно вызывать только внутри CartProvider");
  }

  return value;
};
