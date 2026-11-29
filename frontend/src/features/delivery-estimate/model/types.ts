import type { DeliveryTariff } from "@/entities/delivery";

/** Поля формы расчёта в том виде, как их набрал покупатель. */
export type EstimateFields = {
  city: string;
  postalCode: string;
  weight: string;
  length: string;
  width: string;
  height: string;
};

export type EstimateState = {
  fields: EstimateFields;
  tariffs: DeliveryTariff[];
  pending: boolean;
};

export type EstimateAction =
  | { type: "fields/change"; changes: Partial<EstimateFields> }
  | { type: "estimate/start" }
  | { type: "estimate/success"; tariffs: DeliveryTariff[] }
  | { type: "estimate/error" };
