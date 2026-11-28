import { API_URL, adminRequest, readErrorMessage } from "@/shared/api";
import type { Hero } from "../model/types";

/** Первый экран главной страницы. */
export const fetchHero = async (signal: AbortSignal): Promise<Hero> => {
  const response = await fetch(`${API_URL}/v1/landing/hero`, { signal });

  if (!response.ok) throw new Error(await readErrorMessage(response));

  return response.json();
};

/** Заменить картинку первого экрана. */
export const uploadHeroImage = async (file: File): Promise<Hero> => {
  const body = new FormData();

  body.append("file", file);

  const response = await adminRequest("/landing/hero/image", { method: "PUT", body });

  return response.json();
};

/** Удаляет опубликованную картинку первого экрана. */
export const deleteHeroImage = async (): Promise<Hero> => {
  const response = await adminRequest("/landing/hero/image", { method: "DELETE" });

  return response.json();
};
