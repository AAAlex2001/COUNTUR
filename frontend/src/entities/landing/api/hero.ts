import { getServerResponse } from "@/shared/api/server";
import type { Hero } from "../model/types";

/** Первый экран главной страницы. Картинку для него загружают в админке. */
export const getHero = async (): Promise<Hero> => {
  try {
    const response = await getServerResponse("/v1/landing/hero");

    return await response.json();
  } catch {
    return { image_url: null };
  }
};
