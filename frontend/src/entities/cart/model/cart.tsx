"use client";

import { createContext, useContext, useRef, type ReactNode } from "react";
import { addCartItem, removeCartItem, setCartItemQuantity } from "../api/cart";
import type { Cart } from "./types";
import { useCartContents } from "./use-cart-contents";

/** Корзина и действия с ней, которые раздаёт CartProvider. */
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
  const lastChange = useRef(Promise.resolve(false));

  /**
   * Отправить изменение корзины после предыдущего, чтобы запросы шли в порядке кликов.
   * Запросы прежнего аккаунта отменяет его session, поэтому очередь нового аккаунта их не ждёт,
   * а их ответы не попадают в корзину.
   */
  function changeCart(request: () => Promise<Cart>): Promise<boolean> {
    const change = lastChange.current.then(async () => {
      if (!signedIn || session.aborted) return false;

      const updated = await request();
      if (session.aborted) return false;

      replaceCart(updated);
      return true;
    });

    lastChange.current = change.catch(() => false);
    return change;
  }

  const value: CartValue = {
    cart,
    loaded,
    error,
    addItem: (productId, quantity) => changeCart(() => addCartItem(productId, quantity, session)),
    setQuantity: (productId, quantity) => changeCart(() => setCartItemQuantity(productId, quantity, session)),
    removeItem: (productId) => changeCart(() => removeCartItem(productId, session)),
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
