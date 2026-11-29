import { adminRequest, jsonBody } from "@/shared/api";

/** Вошедший администратор. */
type Admin = {
  login: string;
};

/** Войти в админку. Бэкенд ставит cookie со входом. */
export const login = async (adminLogin: string, password: string): Promise<Admin> => {
  const response = await adminRequest("/auth/login", jsonBody("POST", { login: adminLogin, password }));

  return response.json();
};

/** Выйти из админки. */
export const logout = async (): Promise<void> => {
  await adminRequest("/auth/logout", { method: "POST" });
};

/** Текущий администратор. Без входа запрос падает с ошибкой. */
export const fetchMe = async (): Promise<Admin> => {
  const response = await adminRequest("/auth/me");

  return response.json();
};
