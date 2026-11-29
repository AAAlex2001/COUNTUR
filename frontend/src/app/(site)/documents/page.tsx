import type { Metadata } from "next";
import { DOCUMENTS_PATH } from "@/shared/config/site";
import Documents from "@/widgets/documents";

export const metadata: Metadata = {
  title: "Документы магазина",
  alternates: { canonical: DOCUMENTS_PATH },
};

/** Открыть список документов магазина. */
export default function DocumentsRoute() {
  return (
    <main>
      <Documents />
    </main>
  );
}
