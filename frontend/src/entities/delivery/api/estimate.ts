import { API_URL, jsonBody, readErrorMessage } from "@/shared/api";
import type { DeliveryTariff, Shipment } from "../model/types";

/** Запросить тарифы для посылки. */
export async function estimateDelivery(shipment: Shipment): Promise<DeliveryTariff[]> {
  let response: Response;
  try {
    response = await fetch(`${API_URL}/v1/delivery/estimate`, jsonBody("POST", shipment));
  } catch {
    throw new Error("Не удалось связаться с магазином. Попробуйте ещё раз.");
  }

  if (!response.ok) throw new Error(await readErrorMessage(response));

  return response.json();
}
