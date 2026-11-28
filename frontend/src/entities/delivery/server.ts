import { getServerResponse } from "@/shared/api/server";

/** Проверяет, настроен ли расчёт тарифов на сервере. */
export async function isDeliveryAvailable(): Promise<boolean> {
  try {
    const response = await getServerResponse("/v1/delivery/availability");
    const settings: { available: boolean } = await response.json();

    return settings.available;
  } catch {
    return false;
  }
}
