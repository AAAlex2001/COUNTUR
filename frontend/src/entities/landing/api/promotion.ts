import { getServerResponse } from "@/shared/api/server";
import type { Promotion } from "../model/types";

/** Рекламный блок главной или null, если он не заполнен или скрыт в админке. */
export const getPromotion = async (): Promise<Promotion | null> => {
  try {
    const response = await getServerResponse("/v1/landing/promotion");

    return await response.json();
  } catch {
    return null;
  }
};
