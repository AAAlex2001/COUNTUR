import type { Metadata } from "next";
import { redirect } from "next/navigation";
import { getCollections } from "@/entities/collection";
import {
  CATALOG_PATH,
  CATALOG_PAGE_SIZE,
  catalogPage,
  categoryPath,
  getCatalogFilters,
  getCategories,
  getProducts,
  paramValues,
  type SearchParams,
} from "@/entities/product";
import Catalog from "@/widgets/catalog";
import ProductCardActions from "@/widgets/product-card-actions";

export const dynamic = "force-dynamic";

type Props = {
  searchParams: Promise<SearchParams>;
};

/** Заголовок по категории; страницы с фильтрами, поиском и листанием не индексируются. */
export async function generateMetadata({ searchParams }: Props): Promise<Metadata> {
  const params = await searchParams;
  const categorySlug = typeof params.category === "string" ? params.category : null;
  const filtered = Object.keys(params).some((name) => name !== "category");

  const category = categorySlug
    ? (await getCategories()).find((item) => item.slug === categorySlug)
    : undefined;

  return {
    title: category ? category.name : "Каталог комплектующих",
    description: category
      ? `${category.name} в COUNTUR: цены, характеристики, наличие. Подбор комплектующих для сборки ПК.`
      : "Процессоры, видеокарты, материнские платы и другие комплектующие для сборки ПК",
    alternates: { canonical: category ? categoryPath(category.slug) : CATALOG_PATH },
    robots: filtered ? { index: false, follow: true } : undefined,
  };
}

/** Каталог. Фильтры по характеристикам бэкенд отдаёт только для одной выбранной категории. */
export default async function CatalogRoute({ searchParams }: Props) {
  const params = await searchParams;
  const category = typeof params.category === "string" ? params.category : null;

  const [list, categories, filters, collections] = await Promise.all([
    getProducts(params),
    getCategories(),
    getCatalogFilters(category),
    getCollections("catalog"),
  ]);

  const lastPage = Math.ceil(list.total / CATALOG_PAGE_SIZE);

  if (lastPage > 0 && catalogPage(params.page) > lastPage) {
    const query = new URLSearchParams();

    for (const [name, value] of Object.entries(params)) {
      if (name === "page") continue;

      for (const item of paramValues(value)) query.append(name, item);
    }

    if (lastPage > 1) query.set("page", String(lastPage));

    redirect(query.size ? `${CATALOG_PATH}?${query}` : CATALOG_PATH);
  }

  return (
    <main>
      <Catalog
        actions={ProductCardActions}
        list={list}
        categories={categories}
        filters={filters}
        collections={collections}
        view={params.view === "list" ? "list" : "grid"}
        search={typeof params.q === "string" ? params.q : ""}
      />
    </main>
  );
}
