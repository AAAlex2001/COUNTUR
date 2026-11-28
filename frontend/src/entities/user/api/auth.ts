import { API_URL, readErrorMessage } from "@/shared/api";
import type { User, UserChanges } from "../model/types";

const JSON_HEADERS = { "Content-Type": "application/json" };

/** Запрос к API аккаунта. Cookie со входом браузер прикладывает сам. */
const requestAuth = async (path: string, init?: RequestInit): Promise<Response> => {
  const response = await fetch(`${API_URL}/v1/auth${path}`, { credentials: "include", ...init });

  if (!response.ok) throw new Error(await readErrorMessage(response));

  return response;
};

/** Зарегистрироваться. Бэкенд сразу ставит cookie со входом. */
export const register = async (name: string, email: string, password: string): Promise<User> => {
  const response = await requestAuth("/register", {
    method: "POST",
    headers: JSON_HEADERS,
    body: JSON.stringify({ name, email, password }),
  });

  return response.json();
};

/** Войти по email и паролю. */
export const login = async (email: string, password: string): Promise<User> => {
  const response = await requestAuth("/login", {
    method: "POST",
    headers: JSON_HEADERS,
    body: JSON.stringify({ email, password }),
  });

  return response.json();
};

/** Выйти из аккаунта. */
export const logout = async (): Promise<void> => {
  await requestAuth("/logout", { method: "POST" });
};

/** Изменить профиль: имя, контакты, адрес, уведомления. */
export const updateProfile = async (changes: UserChanges): Promise<User> => {
  const response = await requestAuth("/me", { method: "PATCH", headers: JSON_HEADERS, body: JSON.stringify(changes) });

  return response.json();
};

/** Сменить пароль по текущему. */
export const changePassword = async (currentPassword: string, newPassword: string): Promise<void> => {
  await requestAuth("/password", {
    method: "POST",
    headers: JSON_HEADERS,
    body: JSON.stringify({ current_password: currentPassword, new_password: newPassword }),
  });
};
