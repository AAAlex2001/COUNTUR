import type { AdminUserList } from "@/entities/user";

export type UsersListState = {
  search: string;
  query: string;
  page: number;
  list: AdminUserList | null;
  loading: boolean;
  failed: boolean;
};

export type UsersListAction =
  | { type: "search/change"; value: string }
  | { type: "load/start"; query: string; page: number }
  | { type: "load/success"; list: AdminUserList }
  | { type: "load/error" };

export type PageState = {
  page: number;
  total: number;
  loading: boolean;
  failed: boolean;
};

export type PageAction =
  | { type: "load/start"; page: number }
  | { type: "load/success"; total: number }
  | { type: "load/error" };
