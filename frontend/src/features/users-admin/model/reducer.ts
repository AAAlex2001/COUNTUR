import type { PageAction, PageState, UsersListAction, UsersListState } from "./types";

export const INITIAL_USERS_LIST: UsersListState = {
  search: "",
  query: "",
  page: 1,
  list: null,
  loading: true,
  failed: false,
};

export const INITIAL_PAGE: PageState = { page: 1, total: 0, loading: true, failed: false };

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

/** Обновляет страницу списка в карточке покупателя: заказы, избранное или корзину. */
export const pageReducer = (state: PageState, action: PageAction): PageState => {
  switch (action.type) {
    case "load/start":
      return { ...state, page: action.page, loading: true, failed: false };

    case "load/success":
      return { ...state, total: action.total, loading: false };

    case "load/error":
      return { ...state, loading: false, failed: true };

    default:
      return state;
  }
};
