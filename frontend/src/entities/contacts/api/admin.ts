import { adminRequest, jsonBody } from "@/shared/api";
import type { ContactsSettings } from "../model/types";

/** Загружает все настройки контактов, включая скрытые разделы. */
export const fetchContactsSettings = async (signal: AbortSignal): Promise<ContactsSettings> => {
  const response = await adminRequest("/contacts", { signal });

  return response.json();
};

/** Сохраняет контакты и возвращает проверенные сервером значения. */
export const saveContactsSettings = async (settings: ContactsSettings): Promise<ContactsSettings> => {
  const response = await adminRequest("/contacts", jsonBody("PUT", settings));

  return response.json();
};
