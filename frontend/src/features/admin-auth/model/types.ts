export type LoginFields = {
  login: string;
  password: string;
};

export type LoginState = LoginFields & {
  pending: boolean;
};

export type LoginAction =
  | { type: "fields/change"; changes: Partial<LoginFields> }
  | { type: "submit/start" }
  | { type: "submit/error" };
