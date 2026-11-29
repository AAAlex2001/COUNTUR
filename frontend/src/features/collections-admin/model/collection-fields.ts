import type { AdminCollection, CollectionPayload } from "@/entities/collection";
import type { CollectionFields } from "./types";

/** Поля формы из подборки. Для новой — пустые, с показом на главной. */
export const collectionFields = (collection: AdminCollection | null): CollectionFields => ({
  title: collection?.title ?? "",
  description: collection?.description ?? "",
  showOnHome: collection?.show_on_home ?? true,
  showInCatalog: collection?.show_in_catalog ?? false,
  isActive: collection?.is_active ?? true,
  sortOrder: String(collection?.sort_order ?? 0),
  products: collection?.products ?? [],
});

/** Тело запроса из полей формы. Пустое описание уходит как null. */
export const collectionPayload = (fields: CollectionFields): CollectionPayload => ({
  title: fields.title.trim(),
  description: fields.description.trim() || null,
  show_on_home: fields.showOnHome,
  show_in_catalog: fields.showInCatalog,
  is_active: fields.isActive,
  sort_order: Number(fields.sortOrder) || 0,
  product_ids: fields.products.map((product) => product.id),
});
