import type { ProductSort } from "../model/types";
import { CATALOG_PATH } from "./paths";

/** Сколько товаров на странице каталога. */
export const CATALOG_PAGE_SIZE = 12;

/** Вернуть все значения параметра адреса в исходном порядке. */
export function paramValues(value: string | string[] | null | undefined): string[] {
  if (value == null) return [];

  return Array.isArray(value) ? value : [value];
}

/** Параметры адреса: у имени одно значение, несколько или ничего. */
type ParamValues = { [name: string]: string | string[] | null | undefined };

/** Параметр адреса и одно его значение. */
type ParamPair = [name: string, value: string];

/** Разложить параметры адреса в пары «имя — значение». У повторяющегося параметра — пара на каждое значение. */
export const paramPairs = (params: ParamValues): ParamPair[] => {
  const pairs: ParamPair[] = [];

  for (const [name, value] of Object.entries(params)) {
    const namePairs = paramValues(value).map((item): ParamPair => [name, item]);
    pairs.push(...namePairs);
  }

  return pairs;
};

/** Адрес каталога с теми же фильтрами и указанной страницей. */
export const catalogUrl = (params: ParamValues, page: number): string => {
  const query = new URLSearchParams(paramPairs(params).filter(([name]) => name !== "page"));

  if (page > 1) query.set("page", String(page));

  return query.size ? `${CATALOG_PATH}?${query}` : CATALOG_PATH;
};

/** Номер страницы из адреса, одинаково для запроса товаров и для листалки. Неверный номер — первая страница. */
export function catalogPage(value: string | string[] | null | undefined): number {
  const page = Number(paramValues(value)[0]);
  const offset = (page - 1) * CATALOG_PAGE_SIZE;

  if (page < 1 || !Number.isSafeInteger(page) || !Number.isSafeInteger(offset)) return 1;

  return page;
}

/** Варианты сортировки каталога. */
export const SORT_OPTIONS: { value: ProductSort; label: string }[] = [
  { value: "popular", label: "По популярности" },
  { value: "price_asc", label: "Сначала дешевле" },
  { value: "price_desc", label: "Сначала дороже" },
  { value: "name_asc", label: "По названию: А–Я" },
  { value: "name_desc", label: "По названию: Я–А" },
];
