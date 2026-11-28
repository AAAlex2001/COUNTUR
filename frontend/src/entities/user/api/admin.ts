import { adminRequest } from "@/shared/api";
import { pageQuery } from "@/shared/api/pagination";
import type { AdminUserList, User } from "../model/types";

/** Найти покупателей по имени или почте. */
export async function fetchAdminUsers(
  query: string,
  limit: number,
  offset: number,
): Promise<AdminUserList> {
  const search = encodeURIComponent(query);
  const response = await adminRequest(`/users?q=${search}&${pageQuery(limit, offset)}`);
  return response.json();
}

/** Загрузить профиль покупателя. */
export async function fetchAdminUser(userId: number, signal?: AbortSignal): Promise<User> {
  const response = await adminRequest(`/users/${userId}`, { signal });
  return response.json();
}
