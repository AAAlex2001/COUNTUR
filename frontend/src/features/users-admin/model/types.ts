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

export type PageStatus = {
  page: number;
  total: number;
  loading: boolean;
  failed: boolean;
};
