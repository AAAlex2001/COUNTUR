import type { ProductCardData } from "@/entities/product";

/** Подборка в админке, включая выключенные. */
export type AdminCollection = {
  id: number;
  slug: string;
  title: string;
  description: string | null;
  show_on_home: boolean;
  show_in_catalog: boolean;
  is_active: boolean;
  sort_order: number;
  product_ids: number[];
  products: ProductCardData[];
};

/** Поля подборки для создания и сохранения. */
export type CollectionPayload = {
  title: string;
  description: string | null;
  show_on_home: boolean;
  show_in_catalog: boolean;
  is_active: boolean;
  sort_order: number;
  product_ids: number[];
};
