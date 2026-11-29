"use client";

import { useEffect, useState } from "react";
import { fetchCart } from "../api/cart";
import { EMPTY_CART, type Cart } from "./types";

/** Загрузить корзину при входе и применить изменения покупателя. null в cart — корзина ещё не прочитана. */
export function useCartContents(signedIn: boolean, session: AbortSignal, initialCart: Cart | null) {
  const [owner, setOwner] = useState(session);
  const [cart, setCart] = useState(signedIn ? initialCart : EMPTY_CART);
  const [failed, setFailed] = useState(false);

  // Сменился аккаунт: корзину прежнего покупателя забываем и читаем заново.
  if (owner !== session) {
    setOwner(session);
    setCart(null);
    setFailed(false);
  }

  const loading = signedIn && cart === null && !failed;

  useEffect(() => {
    if (!loading) return;
    const controller = new AbortController();

    fetchCart(controller.signal)
      .then((saved) => {
        if (controller.signal.aborted || session.aborted) return;
        // Ответ на изменение покупателя свежее загруженной корзины — его не затираем.
        setCart((current) => current ?? saved);
      })
      .catch(() => {
        if (controller.signal.aborted || session.aborted) return;
        setFailed(true);
      });

    return () => controller.abort();
  }, [loading, session]);

  const error = failed && cart === null;

  return { cart: cart ?? EMPTY_CART, loaded: !loading, error, replaceCart: setCart };
}
