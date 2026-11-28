import type { UsersListAction, UsersListState } from "./types";

/** Обновляет список покупателей. */
export const usersListReducer = (state: UsersListState, action: UsersListAction): UsersListState => {
  switch (action.type) {
    case "search/change":
      return { ...state, search: action.value };

    case "load/start":
      return { ...state, query: action.query, page: action.page, loading: true, failed: false };

    case "load/success":
      return { ...state, list: action.list, loading: false };

    case "load/error":
      return { ...state, loading: false, failed: true };

    default:
      return state;
  }
};
