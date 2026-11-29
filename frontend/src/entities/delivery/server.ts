import { getServerResponse } from "@/shared/api/server";
import type { DeliveryAvailability } from "./model/types";

/** Проверяет, настроен ли расчёт тарифов на сервере. */
export async function isDeliveryAvailable(): Promise<boolean> {
  try {
    const response = await getServerResponse("/v1/delivery/availability");
    const settings: DeliveryAvailability = await response.json();

    return settings.available;
  } catch {
    return false;
  }
}
