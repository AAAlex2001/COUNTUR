import { API_URL } from "./config";
import { readErrorMessage } from "./errors";

/** Запрос к API из браузера. Cookie со входом браузер прикладывает сам, ошибка HTTP бросается с текстом бэкенда. */
export const apiRequest = async (path: string, init?: RequestInit): Promise<Response> => {
  const response = await fetch(`${API_URL}${path}`, { credentials: "include", ...init });

  if (!response.ok) throw new Error(await readErrorMessage(response));

  return response;
};

/** Параметры запроса с JSON в теле. */
export const jsonBody = (method: string, body: unknown): RequestInit => ({
  method,
  headers: { "Content-Type": "application/json" },
  body: JSON.stringify(body),
});
