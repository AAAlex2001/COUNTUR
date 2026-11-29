import { passwordError } from "@/entities/user";
import { isEmail } from "@/shared/lib/email";
import type { AuthFields, AuthTab } from "./types";

/** Текст первой ошибки в полях входа или регистрации, либо null, если всё заполнено верно. */
export const validateAuth = (tab: AuthTab, fields: AuthFields): string | null => {
  if (tab === "register" && !fields.name.trim()) return "Укажите имя";
  if (!isEmail(fields.email)) return "Укажите корректный email";
  if (!fields.password) return "Укажите пароль";

  if (tab === "login") return null;

  const weakPassword = passwordError(fields.password);
  if (weakPassword) return weakPassword;
  if (fields.password !== fields.confirm) return "Пароли не совпадают";
  if (!fields.agree) return "Нужно согласие с условиями";

  return null;
};
