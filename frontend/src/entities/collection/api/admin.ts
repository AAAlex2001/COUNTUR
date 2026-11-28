import { adminRequest, jsonBody } from "@/shared/api";
import type { AdminCollection, CollectionPayload } from "../model/admin-types";

/** Все подборки, включая выключенные. */
export const fetchCollections = async (): Promise<AdminCollection[]> => {
  const response = await adminRequest("/collections");

  return response.json();
};

/** Подборка для редактирования. */
export const fetchCollection = async (id: number): Promise<AdminCollection> => {
  const response = await adminRequest(`/collections/${id}`);

  return response.json();
};

/** Создать подборку. */
export const createCollection = async (payload: CollectionPayload): Promise<AdminCollection> => {
  const response = await adminRequest("/collections", jsonBody("POST", payload));

  return response.json();
};

/** Сохранить подборку. product_ids заменяет состав целиком. */
export const updateCollection = async (id: number, payload: CollectionPayload): Promise<AdminCollection> => {
  const response = await adminRequest(`/collections/${id}`, jsonBody("PATCH", payload));

  return response.json();
};

/** Удалить подборку. Товары остаются в каталоге. */
export const deleteCollection = async (id: number): Promise<void> => {
  await adminRequest(`/collections/${id}`, { method: "DELETE" });
};
