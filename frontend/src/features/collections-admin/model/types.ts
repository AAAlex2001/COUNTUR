import type { AdminCollection } from "@/entities/collection";
import type { ProductCardData } from "@/entities/product";

export type CollectionFields = {
  title: string;
  description: string;
  showOnHome: boolean;
  showInCatalog: boolean;
  isActive: boolean;
  sortOrder: string;
  products: ProductCardData[];
};

export type CollectionErrors = {
  title?: string;
  sortOrder?: string;
};

export type ListState = {
  collections: AdminCollection[] | null;
  failed: boolean;
};

export type ListAction = { type: "load/success"; collections: AdminCollection[] } | { type: "load/error" };

export type EditorState = {
  status: "loading" | "ready" | "failed";
  collection: AdminCollection | null;
};

export type EditorAction =
  | { type: "load/success"; collection: AdminCollection | null }
  | { type: "load/error" }
  | { type: "collection/change"; collection: AdminCollection };

export type FormState = {
  fields: CollectionFields;
  pending: boolean;
  showErrors: boolean;
};

export type FormAction =
  | { type: "fields/change"; changes: Partial<CollectionFields> }
  | { type: "errors/show" }
  | { type: "save/start" }
  | { type: "save/finish" };

export type PickerState = {
  query: string;
  results: ProductCardData[];
  loading: boolean;
  failed: boolean;
};

export type PickerAction =
  | { type: "query/change"; query: string }
  | { type: "results/finish"; results: ProductCardData[] }
  | { type: "results/error" }
  | { type: "results/retry" }
  | { type: "clear" };
