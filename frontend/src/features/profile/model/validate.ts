import { passwordError } from "@/entities/user";
import type { PasswordFields, ProfileFields } from "./types";

/** Текст ошибки в личных данных или null, если всё заполнено верно. */
export const validateProfile = (fields: ProfileFields): string | null => {
  if (!fields.name.trim()) return "Укажите имя";

  return null;
};

/** Текст первой ошибки в полях смены пароля или null, если всё заполнено верно. */
export const validatePassword = (fields: PasswordFields): string | null => {
  if (!fields.current) return "Укажите текущий пароль";

  const weakPassword = passwordError(fields.next);
  if (weakPassword) return weakPassword;
  if (fields.next !== fields.confirm) return "Пароли не совпадают";

  return null;
};
