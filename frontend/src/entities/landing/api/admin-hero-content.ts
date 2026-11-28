import { adminRequest, jsonBody } from "@/shared/api";
import type { HeroContent } from "../model/types";

/** Загружает содержимое первого экрана для редактирования. */
export const fetchHeroContent = async (signal: AbortSignal): Promise<HeroContent> => {
  const response = await adminRequest("/landing/hero/content", { signal });

  return response.json();
};

/** Публикует тексты, кнопки и показатели первого экрана. */
export const saveHeroContent = async (content: HeroContent): Promise<HeroContent> => {
  const response = await adminRequest("/landing/hero/content", jsonBody("PUT", content));

  return response.json();
};
