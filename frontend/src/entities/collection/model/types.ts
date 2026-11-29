import type { ProductCardData } from "@/entities/product";

/** Включённая подборка с товарами для сайта. */
export type Collection = {
  id: number;
  slug: string;
  title: string;
  description: string | null;
  products: ProductCardData[];
};

/** Где показывать подборку: на главной или в каталоге. */
export type Placement = "home" | "catalog";
