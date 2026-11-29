import type { Metadata } from "next";
import { redirect } from "next/navigation";
import { getCollections } from "@/entities/collection";
import {
  CATALOG_PATH,
  CATALOG_PAGE_SIZE,
  catalogPage,
  catalogUrl,
  categoryPath,
  getCatalogFilters,
  getCategories,
  getProducts,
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
  const robots = filtered ? { index: false, follow: true } : undefined;

  const categories = categorySlug ? await getCategories() : [];
  const category = categories.find((item) => item.slug === categorySlug);

  if (!category) {
    return {
      title: "Каталог комплектующих",
      description: "Процессоры, видеокарты, материнские платы и другие комплектующие для сборки ПК",
      alternates: { canonical: CATALOG_PATH },
      robots,
    };
  }

  return {
    title: category.name,
    description: `${category.name} в COUNTUR: цены, характеристики, наличие. Подбор комплектующих для сборки ПК.`,
    alternates: { canonical: categoryPath(category.slug) },
    robots,
  };
}

/** Каталог. Фильтры по характеристикам бэкенд отдаёт только для одной выбранной категории. */
export default async function CatalogRoute({ searchParams }: Props) {
  const params = await searchParams;
  const categorySlug = typeof params.category === "string" ? params.category : null;

  const [list, categories, filters, collections] = await Promise.all([
    getProducts(params),
    getCategories(),
    getCatalogFilters(categorySlug),
    getCollections("catalog"),
  ]);

  const lastPage = Math.ceil(list.total / CATALOG_PAGE_SIZE);
  const pageAfterLast = lastPage > 0 && catalogPage(params.page) > lastPage;

  if (pageAfterLast) redirect(catalogUrl(params, lastPage));

  const category = categories.find((item) => item.slug === categorySlug);
  const view = params.view === "list" ? "list" : "grid";
  const search = typeof params.q === "string" ? params.q : "";

  return (
    <main>
      <Catalog
        actions={ProductCardActions}
        list={list}
        category={category}
        categories={categories}
        filters={filters}
        collections={collections}
        view={view}
        search={search}
      />
    </main>
  );
}
