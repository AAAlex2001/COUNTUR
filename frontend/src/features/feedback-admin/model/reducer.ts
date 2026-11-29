import type { ListAction, ListState, MessageAction, MessageState } from "./types";

export const INITIAL_LIST: ListState = {
  query: { filter: "new", page: 1 },
  list: null,
  loading: true,
  failed: false,
};

export const INITIAL_MESSAGE: MessageState = {
  message: null,
  failed: false,
  reply: "",
  pending: false,
  showErrors: false,
};

/** Обновляет список обращений. */
export const listReducer = (state: ListState, action: ListAction): ListState => {
  switch (action.type) {
    case "load/start":
      return { ...state, query: action.query, loading: true, failed: false };

    case "load/success":
      return { ...state, list: action.list, loading: false };

    case "load/error":
      return { ...state, list: null, loading: false, failed: true };

    default:
      return state;
  }
};

/** Обновляет открытое обращение и состояние ответа. */
export const messageReducer = (state: MessageState, action: MessageAction): MessageState => {
  switch (action.type) {
    case "load/success":
      return { ...state, message: action.message, failed: false };

    case "load/error":
      return { ...state, failed: true };

    case "reply/change":
      return { ...state, reply: action.reply };

    case "errors/show":
      return { ...state, showErrors: true };

    case "send/start":
      return { ...state, pending: true };

    case "send/success":
      return {
        ...state,
        message: action.message,
        reply: state.reply === action.sentDraft ? "" : state.reply,
        pending: false,
        showErrors: false,
      };

    case "send/error":
      return { ...state, pending: false };

    default:
      return state;
  }
};
