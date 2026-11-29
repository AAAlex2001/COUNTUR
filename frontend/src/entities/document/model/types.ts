/** Документ магазина: оферта, политика и другие. */
export type LegalDocument = {
  slug: string;
  title: string;
  description: string;
  content: string;
  updated_at: string;
};

/** Поля документа для сохранения новой редакции. */
export type DocumentFields = {
  title: string;
  description: string;
  content: string;
};
