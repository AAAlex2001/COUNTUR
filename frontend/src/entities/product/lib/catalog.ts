import type { ProductSort } from "../model/types";

export const CATALOG_PAGE_SIZE = 12;

/** Вернуть все значения параметра адреса в исходном порядке. */
export function paramValues(value: string | string[] | null | undefined): string[] {
  if (value == null) return [];

  return Array.isArray(value) ? value : [value];
}

/** Читать номер страницы одинаково для запроса товаров и для листалки. */
export function catalogPage(value: string | string[] | null | undefined): number {
  const page = Number(Array.isArray(value) ? value[0] : value);

  return page >= 1 && Number.isSafeInteger(page) && Number.isSafeInteger((page - 1) * CATALOG_PAGE_SIZE)
    ? page
    : 1;
}

export const SORT_OPTIONS: { value: ProductSort; label: string }[] = [
  { value: "popular", label: "По популярности" },
  { value: "price_asc", label: "Сначала дешевле" },
  { value: "price_desc", label: "Сначала дороже" },
  { value: "name_asc", label: "По названию: А–Я" },
  { value: "name_desc", label: "По названию: Я–А" },
];
