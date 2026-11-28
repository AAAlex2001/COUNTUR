import { API_URL } from "./config";
import { readErrorMessage } from "./errors";

/** Запрос к админскому API. Cookie со входом браузер прикладывает сам. */
export const adminRequest = async (path: string, init?: RequestInit): Promise<Response> => {
  const response = await fetch(`${API_URL}/v1/admin${path}`, { credentials: "include", ...init });

  if (!response.ok) throw new Error(await readErrorMessage(response));

  return response;
};

/** Параметры запроса с JSON в теле. */
export const jsonBody = (method: string, body: unknown): RequestInit => ({
  method,
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify(body),
});
