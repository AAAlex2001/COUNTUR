import type { Availability, Product } from "./types";

/** Публикация товара. */
export type PublicationStatus = "draft" | "published" | "unpublished";

/** Параметр характеристик категории. */
export type AdminAttribute = {
  id: number;
  group: string;
  name: string;
};

/** Категория в админке вместе с параметрами характеристик. */
export type AdminCategory = {
  id: number;
  name: string;
  attributes: AdminAttribute[];
};

/** Новый параметр характеристик. */
export type AttributePayload = {
  group: string;
  name: string;
};

/** Товар в админке, включая черновики. */
export type AdminProduct = Product & {
  category_id: number;
  brand_id: number | null;
  stock_quantity: number | null;
  status: PublicationStatus;
  sort_order: number;
  created_at: string;
  updated_at: string;
};

/** Страница товаров в админке. */
export type AdminProductList = {
  products: AdminProduct[];
  total: number;
};

/** Поля товара для создания и сохранения. */
export type ProductPayload = {
  name: string;
  sku: string | null;
  category_id: number;
  brand_name: string | null;
  short_description: string | null;
  description: string | null;
  highlights: string[];
  price: string;
  old_price: string | null;
  stock_quantity: number | null;
  availability: Availability;
  is_hit: boolean;
  sort_order: number;
  specs: { attribute_id: number; value: string }[];
};
