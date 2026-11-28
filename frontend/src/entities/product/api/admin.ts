import { adminRequest, jsonBody } from "@/shared/api";
import type {
  AdminCategory,
  AdminProduct,
  AdminProductList,
  AttributePayload,
  ProductPayload,
  PublicationStatus,
} from "../model/admin-types";
import type { Brand } from "../model/types";

/** Страница списка товаров, включая черновики. */
export const fetchAdminProducts = async (query: string, limit: number, offset: number): Promise<AdminProductList> => {
  const params = new URLSearchParams({ limit: String(limit), offset: String(offset) });

  if (query) params.set("q", query);

  const response = await adminRequest(`/products?${params}`);

  return response.json();
};

/** Найти товары для добавления в подборку. */
export const searchAdminProducts = async (query: string) => {
  const list = await fetchAdminProducts(query, 8, 0);
  return list.products;
};

/** Товар для редактирования. */
export const fetchAdminProduct = async (id: number): Promise<AdminProduct> => {
  const response = await adminRequest(`/products/${id}`);

  return response.json();
};

/** Категории вместе с параметрами характеристик. */
export const fetchAdminCategories = async (): Promise<AdminCategory[]> => {
  const response = await adminRequest("/categories");

  return response.json();
};

/** Добавить параметр в набор характеристик категории. Возвращает категорию целиком. */
export const createAttribute = async (categoryId: number, payload: AttributePayload): Promise<AdminCategory> => {
  const response = await adminRequest(`/categories/${categoryId}/attributes`, jsonBody("POST", payload));

  return response.json();
};

/** Все бренды. */
export const fetchAdminBrands = async (): Promise<Brand[]> => {
  const response = await adminRequest("/brands");

  return response.json();
};

/** Создать товар. Он создаётся черновиком. */
export const createProduct = async (payload: ProductPayload): Promise<AdminProduct> => {
  const response = await adminRequest("/products", jsonBody("POST", payload));

  return response.json();
};

/** Сохранить поля товара. */
export const updateProduct = async (id: number, payload: ProductPayload): Promise<AdminProduct> => {
  const response = await adminRequest(`/products/${id}`, jsonBody("PATCH", payload));

  return response.json();
};

/** Опубликовать товар или снять его с публикации. */
export const setProductStatus = async (id: number, status: PublicationStatus): Promise<AdminProduct> => {
  const response = await adminRequest(`/products/${id}`, jsonBody("PATCH", { status }));

  return response.json();
};

/** Удалить товар вместе с фото. */
export const deleteProduct = async (id: number): Promise<void> => {
  await adminRequest(`/products/${id}`, { method: "DELETE" });
};

/** Загрузить фото товара. Оно становится последним в галерее. */
export const uploadProductImage = async (id: number, file: File): Promise<AdminProduct> => {
  const body = new FormData();

  body.append("file", file);

  const response = await adminRequest(`/products/${id}/images`, { method: "POST", body });

  return response.json();
};

/** Удалить фото товара. */
export const deleteProductImage = async (id: number, imageId: number): Promise<AdminProduct> => {
  const response = await adminRequest(`/products/${id}/images/${imageId}`, { method: "DELETE" });

  return response.json();
};

/** Задать порядок фото. Первое становится главным. */
export const reorderProductImages = async (id: number, imageIds: number[]): Promise<AdminProduct> => {
  const response = await adminRequest(
    `/products/${id}/images/order`,
    jsonBody("PUT", { image_ids: imageIds }),
  );

  return response.json();
};
