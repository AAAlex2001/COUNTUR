import { cache } from "react";
import { getServerResponse } from "@/shared/api/server";
import type { ContactsSettings } from "../model/types";

/** Публичные настройки страницы контактов. */
export const getContacts = cache(async (): Promise<ContactsSettings | null> => {
  try {
    const response = await getServerResponse("/v1/contacts");

    return await response.json();
  } catch {
    return null;
  }
});
