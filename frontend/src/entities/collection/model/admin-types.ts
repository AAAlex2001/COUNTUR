import type { ProductCardData } from "@/entities/product";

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

export type CollectionPayload = {
  title: string;
  description: string | null;
  show_on_home: boolean;
  show_in_catalog: boolean;
  is_active: boolean;
  sort_order: number;
  product_ids: number[];
};
