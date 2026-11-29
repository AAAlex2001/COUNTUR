import { PARCEL_FIELDS } from "../config/parcel-fields";
import type { EstimateFields } from "./types";

/** Целое число от 1 до max. */
const isWholeNumberUpTo = (text: string, max: number): boolean => {
  const value = Number(text);

  return Number.isInteger(value) && value >= 1 && value <= max;
};

/** Текст первой ошибки в параметрах посылки или null, если всё заполнено верно. */
export const validateEstimate = (fields: EstimateFields): string | null => {
  if (fields.city.trim().length < 2) return "Введите город";

  const postalCode = fields.postalCode.trim();
  if (postalCode !== "" && !/^\d{6}$/.test(postalCode)) return "Почтовый индекс — это 6 цифр";

  const wrong = PARCEL_FIELDS.find((field) => !isWholeNumberUpTo(fields[field.name], field.max));
  if (wrong) return `${wrong.label}: укажите целое число от 1 до ${wrong.max}`;

  return null;
};
