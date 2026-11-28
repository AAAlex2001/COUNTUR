import type { AdminCategory, AdminProduct, ProductPayload } from "@/entities/product";
import type { ProductFields } from "./types";

/** Поля формы из товара. Для нового товара — пустые, с первой категорией. */
export const productFields = (product: AdminProduct | null, categories: AdminCategory[]): ProductFields => ({
  name: product?.name ?? "",
  sku: product?.sku ?? "",
  categoryId: String(product?.category_id ?? categories[0]?.id ?? ""),
  brand: product?.brand?.name ?? "",
  shortDescription: product?.short_description ?? "",
  description: product?.description ?? "",
  highlights: product?.highlights.join("\n") ?? "",
  price: product?.price ?? "",
  oldPrice: product?.old_price ?? "",
  stockQuantity: String(product?.stock_quantity ?? ""),
  availability: product?.availability ?? "in_stock",
  isHit: product?.is_hit ?? false,
  sortOrder: String(product?.sort_order ?? 0),
  specs: Object.fromEntries(product?.specs.map((spec) => [spec.attribute_id, spec.value]) ?? []),
});

/** Тело запроса из полей формы. Пустые необязательные поля уходят как null. */
export const productPayload = (fields: ProductFields, category: AdminCategory): ProductPayload => ({
  name: fields.name.trim(),
  sku: fields.sku.trim() || null,
  category_id: category.id,
  brand_name: fields.brand.trim() || null,
  short_description: fields.shortDescription.trim() || null,
  description: fields.description.trim() || null,
  highlights: fields.highlights
    .split("\n")
    .map((line) => line.trim())
    .filter(Boolean),
  price: fields.price.trim().replace(",", "."),
  old_price: fields.oldPrice.trim().replace(",", ".") || null,
  stock_quantity: fields.stockQuantity.trim() ? Number(fields.stockQuantity) : null,
  availability: fields.availability,
  is_hit: fields.isHit,
  sort_order: Number(fields.sortOrder) || 0,
  specs: category.attributes
    .map((attribute) => ({
      attribute_id: attribute.id,
      value: fields.specs[attribute.id]?.trim() ?? "",
    }))
    .filter((spec) => spec.value !== ""),
});
