import type { LoginAction, LoginState } from "./types";

/** Обновляет поля входа администратора и результат проверки. */
export const loginReducer = (state: LoginState, action: LoginAction): LoginState => {
  switch (action.type) {
    case "field/change":
      return { ...state, [action.field]: action.value };

    case "submit/start":
      return { ...state, pending: true };

    case "submit/error":
      return { ...state, pending: false };

    default:
      return state;
  }
};
