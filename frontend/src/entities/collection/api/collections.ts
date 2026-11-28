import { getServerResponse } from "@/shared/api/server";
import type { Collection, Placement } from "../model/types";

/** Включённые подборки с товарами. С placement — только для главной или каталога. */
export const getCollections = async (placement?: Placement): Promise<Collection[]> => {
  try {
    const response = await getServerResponse(placement ? `/v1/collections?placement=${placement}` : "/v1/collections");

    return await response.json();
  } catch {
    return [];
  }
};

/** Одна подборка по адресу. Выключенная или несуществующая — null. */
export const getCollection = async (slug: string): Promise<Collection | null> => {
  try {
    const response = await getServerResponse(`/v1/collections/${encodeURIComponent(slug)}`);

    return await response.json();
  } catch {
    return null;
  }
};
