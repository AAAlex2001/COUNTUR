"use client";

import { useEffect, useState } from "react";
import { fetchCart } from "../api/cart";
import { EMPTY_CART, type Cart } from "./types";

/** Загрузить корзину при входе и применить изменения покупателя. */
export function useCartContents(signedIn: boolean, session: AbortSignal, initialCart: Cart | null) {
  const [owner, setOwner] = useState(session);
  const [cart, setCart] = useState(signedIn ? initialCart : EMPTY_CART);
  const [failed, setFailed] = useState(false);

  if (owner !== session) {
    setOwner(session);
    setCart(null);
    setFailed(false);
  }

  const loading = signedIn && cart === null && !failed;

  useEffect(() => {
    if (!loading) return;
    const request = new AbortController();

    fetchCart(request.signal)
      .then((saved) => {
        if (!request.signal.aborted && !session.aborted) setCart((current) => current ?? saved);
      })
      .catch(() => {
        if (!request.signal.aborted && !session.aborted) setFailed(true);
      });

    return () => request.abort();
  }, [loading, session]);

  return { cart: cart ?? EMPTY_CART, loaded: !loading, error: failed && !cart, replaceCart: setCart };
}
