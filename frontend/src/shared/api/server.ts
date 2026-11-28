import { API_INTERNAL_URL } from "./config";

/** Запрос к бэкенду с сервера Next.js. */
export const internalFetch = (path: string, init?: RequestInit) =>
  fetch(`${API_INTERNAL_URL}${path}`, init);

/** Прочитать ресурс на сервере с cookie покупателя, если они переданы. */
export async function getServerResponse(path: string, headers?: HeadersInit): Promise<Response> {
  const response = await internalFetch(path, { cache: "no-store", headers });

  if (!response.ok) throw new Error(`API вернул HTTP ${response.status}`);

  return response;
}
