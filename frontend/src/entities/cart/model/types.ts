import type { Availability, Brand } from "@/entities/product";

/** Товар внутри строки корзины. */
export type CartProduct = {
  id: number;
  slug: string;
  name: string;
  brand: Brand | null;
  highlights: string[];
  price: string;
  old_price: string | null;
  availability: Availability;
  image_url: string | null;
};

/** Строка корзины: товар, количество и стоимость. */
export type CartItem = {
  product: CartProduct;
  quantity: number;
  subtotal: string;
};

/** Страница корзины покупателя в админке. */
export type CartPage = {
  items: CartItem[];
  total: number;
};

/** Корзина покупателя целиком. */
export type Cart = {
  items: CartItem[];
  total_quantity: number;
  total: string;
};

/** Пустая корзина: для гостя и до загрузки. */
export const EMPTY_CART: Cart = { items: [], total_quantity: 0, total: "0" };
