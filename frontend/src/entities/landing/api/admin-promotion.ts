import { adminRequest, jsonBody } from "@/shared/api";
import type { Promotion, PromotionFields } from "../model/types";

/** Загрузить акцию для редактора. */
export const fetchPromotion = async (signal: AbortSignal): Promise<Promotion> => {
  const response = await adminRequest("/landing/promotion", { signal });

  return response.json();
};

/** Сохранить настройки акции. */
export async function savePromotion(promotion: PromotionFields): Promise<Promotion> {
  const fields: PromotionFields = {
    label: promotion.label,
    title: promotion.title,
    text: promotion.text,
    button_label: promotion.button_label,
    button_url: promotion.button_url,
    is_visible: promotion.is_visible,
  };

  const response = await adminRequest("/landing/promotion", jsonBody("PUT", fields));

  return response.json();
}

/** Заменить картинку рекламного блока. */
export const uploadPromotionImage = async (file: File): Promise<Promotion> => {
  const body = new FormData();

  body.append("file", file);

  const response = await adminRequest("/landing/promotion/image", { method: "PUT", body });

  return response.json();
};
