import { API_INTERNAL_URL } from "./config";

/** Прочитать ресурс на сервере с cookie покупателя, если они переданы. */
export const getServerResponse = async (path: string, headers?: HeadersInit): Promise<Response> => {
  const response = await fetch(`${API_INTERNAL_URL}${path}`, { cache: "no-store", headers });

  if (!response.ok) throw new Error(`API вернул HTTP ${response.status}`);

  return response;
};
