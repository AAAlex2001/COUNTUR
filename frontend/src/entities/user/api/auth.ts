import { apiRequest, jsonBody } from "@/shared/api";
import type { User, UserChanges } from "../model/types";

/** Зарегистрироваться. Бэкенд сразу ставит cookie со входом. */
export const register = async (name: string, email: string, password: string): Promise<User> => {
  const response = await apiRequest("/v1/auth/register", jsonBody("POST", { name, email, password }));

  return response.json();
};

/** Войти по email и паролю. */
export const login = async (email: string, password: string): Promise<User> => {
  const response = await apiRequest("/v1/auth/login", jsonBody("POST", { email, password }));

  return response.json();
};

/** Выйти из аккаунта. */
export const logout = async (): Promise<void> => {
  await apiRequest("/v1/auth/logout", { method: "POST" });
};

/** Изменить профиль: имя, контакты, адрес, уведомления. */
export const updateProfile = async (changes: UserChanges): Promise<User> => {
  const response = await apiRequest("/v1/auth/me", jsonBody("PATCH", changes));

  return response.json();
};

/** Сменить пароль по текущему. */
export const changePassword = async (currentPassword: string, newPassword: string): Promise<void> => {
  await apiRequest("/v1/auth/password", jsonBody("POST", { current_password: currentPassword, new_password: newPassword }));
};
