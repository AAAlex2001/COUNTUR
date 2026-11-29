import type { EstimateAction, EstimateState } from "./types";

export const INITIAL_ESTIMATE: EstimateState = {
  fields: { city: "", postalCode: "", weight: "", length: "", width: "", height: "" },
  tariffs: [],
  pending: false,
};

/** Обновляет форму расчёта доставки и найденные тарифы. Правка полей сбрасывает прежний расчёт. */
export const estimateReducer = (state: EstimateState, action: EstimateAction): EstimateState => {
  switch (action.type) {
    case "fields/change":
      return { ...state, fields: { ...state.fields, ...action.changes }, tariffs: [] };

    case "estimate/start":
      return { ...state, pending: true, tariffs: [] };

    case "estimate/success":
      return { ...state, pending: false, tariffs: action.tariffs };

    case "estimate/error":
      return { ...state, pending: false };

    default:
      return state;
  }
};
