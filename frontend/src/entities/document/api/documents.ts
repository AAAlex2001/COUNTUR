import { getServerResponse } from "@/shared/api/server";
import type { LegalDocument } from "../model/types";

/** Документ магазина по адресу. Несуществующий или недоступный — null. */
export const getDocument = async (slug: string): Promise<LegalDocument | null> => {
  try {
    const response = await getServerResponse(`/v1/documents/${encodeURIComponent(slug)}`);

    return await response.json();
  } catch {
    return null;
  }
};
