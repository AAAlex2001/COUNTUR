import type { ContactsAction, ContactsState } from "./types";

export const INITIAL_CONTACTS: ContactsState = { status: "loading", settings: null, saving: false };

/** Обновляет загруженные контакты, черновик формы и состояние сохранения. */
export const contactsReducer = (state: ContactsState, action: ContactsAction): ContactsState => {
  switch (action.type) {
    case "load/start":
      return { ...state, status: "loading" };

    case "load/success":
      return { ...state, status: "ready", settings: action.settings };

    case "load/error":
      return { ...state, status: "failed" };

    case "fields/change":
      return { ...state, settings: state.settings && { ...state.settings, ...action.changes } };

    case "save/start":
      return { ...state, saving: true };

    case "save/success":
      return { ...state, settings: action.settings, saving: false };

    case "save/error":
      return { ...state, saving: false };

    default:
      return state;
  }
};
