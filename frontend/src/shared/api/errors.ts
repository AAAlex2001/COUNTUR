type ValidationItem = {
  msg?: string;
};

type ErrorBody = {
  detail?: string | (ValidationItem | null)[];
};

/** Достать текст ошибки из ответа бэкенда: detail-строку или сообщения валидации, иначе код ответа. */
export const readErrorMessage = async (response: Response): Promise<string> => {
  const fallback = `Ошибка ${response.status}`;
  const body: ErrorBody | null = await response.json().catch(() => null);
  const detail = body?.detail;

  if (typeof detail === "string") return detail;
  if (!Array.isArray(detail)) return fallback;

  const messages = detail.map((item) => item?.msg ?? "").filter((message) => message !== "");

  return messages.length > 0 ? messages.join(". ") : fallback;
};
