import type {
  AdminCategory,
  AttributePayload,
  AdminProduct,
  AdminProductList,
  Availability,
  Brand,
} from "@/entities/product";

export type ProductFields = {
  name: string;
  sku: string;
  categoryId: string;
  brand: string;
  shortDescription: string;
  description: string;
  highlights: string;
  price: string;
  oldPrice: string;
  stockQuantity: string;
  availability: Availability;
  isHit: boolean;
  sortOrder: string;
  specs: { [attributeId: number]: string };
};

export type ProductErrors = {
  name?: string;
  categoryId?: string;
  price?: string;
  oldPrice?: string;
  stockQuantity?: string;
  sortOrder?: string;
  highlights?: string;
};

export type DraftImage = {
  id: string;
  url: string;
  file: File;
};

export type ListState = {
  search: string;
  query: string;
  page: number;
  list: AdminProductList | null;
  loading: boolean;
  failed: boolean;
};

export type ListAction =
  | { type: "search/change"; value: string }
  | { type: "load/start"; query: string; page: number }
  | { type: "load/success"; list: AdminProductList }
  | { type: "load/error" };

export type EditorState = {
  status: "loading" | "ready" | "failed";
  categories: AdminCategory[];
  brands: Brand[];
  product: AdminProduct | null;
};

export type EditorAction =
  | {
      type: "load/success";
      categories: AdminCategory[];
      brands: Brand[];
      product: AdminProduct | null;
    }
  | { type: "load/error" }
  | { type: "product/change"; product: AdminProduct }
  | { type: "brand/add"; brand: Brand }
  | { type: "category/change"; category: AdminCategory };

export type FormState = {
  fields: ProductFields;
  createdId: number | null;
  pending: boolean;
  showErrors: boolean;
};

export type FormAction =
  | { type: "fields/change"; changes: Partial<ProductFields> }
  | { type: "errors/show" }
  | { type: "save/start" }
  | { type: "save/success" }
  | { type: "save/error" }
  | { type: "create/success"; id: number };

export type AttributeErrors = {
  group?: string;
  name?: string;
};

export type AttributeState = {
  fields: AttributePayload;
  pending: boolean;
  showErrors: boolean;
};

export type AttributeAction =
  | { type: "fields/change"; changes: Partial<AttributePayload> }
  | { type: "errors/show" }
  | { type: "save/start" }
  | { type: "save/success" }
  | { type: "save/error" };
