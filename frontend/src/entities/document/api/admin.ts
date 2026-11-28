import { adminRequest, jsonBody } from "@/shared/api";
import type { DocumentFields, LegalDocument } from "../model/types";

/** Все документы магазина. */
export const fetchDocuments = async (): Promise<LegalDocument[]> => {
  const response = await adminRequest("/documents");

  return response.json();
};

/** Документ для редактирования. */
export const fetchDocument = async (slug: string): Promise<LegalDocument> => {
  const response = await adminRequest(`/documents/${encodeURIComponent(slug)}`);

  return response.json();
};

/** Сохранить новую редакцию документа. */
export const updateDocument = async (slug: string, fields: DocumentFields): Promise<LegalDocument> => {
  const response = await adminRequest(`/documents/${encodeURIComponent(slug)}`, jsonBody("PUT", fields));

  return response.json();
};
