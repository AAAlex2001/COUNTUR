import type { LoginAction, LoginState } from "./types";

export const INITIAL_LOGIN: LoginState = { login: "", password: "", pending: false };

/** Обновляет поля входа администратора и результат проверки. */
export const loginReducer = (state: LoginState, action: LoginAction): LoginState => {
  switch (action.type) {
    case "fields/change":
      return { ...state, ...action.changes };

    case "submit/start":
      return { ...state, pending: true };

    case "submit/error":
      return { ...state, pending: false };

    default:
      return state;
  }
};
