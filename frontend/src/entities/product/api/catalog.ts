import { getServerResponse } from "@/shared/api/server";
import { CATALOG_PAGE_SIZE, catalogPage, paramValues } from "../lib/catalog";
import type { CatalogFilters, Category, ProductList, SitemapEntry } from "../model/types";

export type SearchParams = { [name: string]: string | string[] | undefined };

const API_PARAMS = ["q", "category", "brand", "in_stock", "price_min", "price_max", "spec", "sort"];

const FEATURED_LIMIT = 12;

const EMPTY_LIST: ProductList = { products: [], total: 0 };

const EMPTY_FILTERS: CatalogFilters = {
  price_min: null,
  price_max: null,
  brands: [],
  attributes: [],
};

/** Страница каталога. Параметры адреса называются как в API и уходят туда как есть. */
export const getProducts = async (params: SearchParams): Promise<ProductList> => {
  const query = new URLSearchParams();

  for (const name of API_PARAMS) {
    for (const value of paramValues(params[name])) {
      if (value) query.append(name, value);
    }
  }

  const page = catalogPage(params.page);

  query.set("limit", String(CATALOG_PAGE_SIZE));
  query.set("offset", String((page - 1) * CATALOG_PAGE_SIZE));

  try {
    const response = await getServerResponse(`/v1/products?${query}`);

    return await response.json();
  } catch {
    return EMPTY_LIST;
  }
};

/** Хиты и товары со скидкой для главной страницы. */
export const getFeaturedProducts = async (): Promise<ProductList> => {
  try {
    const response = await getServerResponse(`/v1/products?featured=true&limit=${FEATURED_LIMIT}`);

    return await response.json();
  } catch {
    return EMPTY_LIST;
  }
};

/** Категории с количеством товаров в каждой. */
export const getCategories = async (): Promise<Category[]> => {
  try {
    const response = await getServerResponse("/v1/categories");

    return await response.json();
  } catch {
    return [];
  }
};

/** Адреса всех опубликованных товаров с датой изменения — для карты сайта. */
export const getProductsSitemap = async (): Promise<SitemapEntry[]> => {
  try {
    const response = await getServerResponse("/v1/products/sitemap");

    return await response.json();
  } catch {
    return [];
  }
};

/** Данные для панели фильтров: цены, бренды и характеристики категории. */
export const getCatalogFilters = async (categorySlug: string | null): Promise<CatalogFilters> => {
  const search = categorySlug ? `?category=${encodeURIComponent(categorySlug)}` : "";

  try {
    const response = await getServerResponse(`/v1/catalog/filters${search}`);

    return await response.json();
  } catch {
    return EMPTY_FILTERS;
  }
};
