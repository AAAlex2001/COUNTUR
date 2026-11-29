import type { User } from "@/entities/user";
import type { CheckoutAction, CheckoutState } from "./types";

/** Начало оформления: первый шаг, имя и email подставлены из аккаунта. */
export const initialCheckout = (user: User): CheckoutState => ({
  step: 0,
  contacts: { firstName: user.name, lastName: "", phone: "", email: user.email, city: "" },
  consent: false,
});

/** Обновляет шаг оформления заказа и введённые контакты. */
export const checkoutReducer = (state: CheckoutState, action: CheckoutAction): CheckoutState => {
  switch (action.type) {
    case "contacts/change":
      return { ...state, contacts: { ...state.contacts, ...action.changes } };

    case "consent/change":
      return { ...state, consent: action.value };

    case "step/open":
      return { ...state, step: action.step };

    default:
      return state;
  }
};
