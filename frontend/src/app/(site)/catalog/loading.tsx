import { CatalogLoading } from "@/widgets/catalog";

/** Показывается, пока сервер собирает каталог. */
export default function Loading() {
  return (
    <main>
      <CatalogLoading />
    </main>
  );
}
