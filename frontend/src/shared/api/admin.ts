import { apiRequest } from "./request";

/** Запрос к админскому API. */
export const adminRequest = (path: string, init?: RequestInit): Promise<Response> =>
  apiRequest(`/v1/admin${path}`, init);
