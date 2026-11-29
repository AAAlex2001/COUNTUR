import cn from "classnames";
import type { Collection } from "@/entities/collection";
import {
  CATALOG_PAGE_SIZE,
  CATALOG_PATH,
  ProductCard,
  type ProductActions,
  type CatalogFilters,
  type CatalogView,
  type Category,
  type ProductList,
} from "@/entities/product";
import {
  CatalogPagination,
  CatalogParamsProvider,
  CatalogResults,
  Filters,
  SearchFilter,
  SortSelect,
  ViewToggle,
} from "@/features/catalog-filter";
import { plural } from "@/shared/lib/text";
import Button from "@/shared/ui/button";
import CatalogCollections from "./ui/collections";
import CatalogHeading from "./ui/heading";
import styles from "./style.module.scss";

export { default as CatalogLoading } from "./ui/loading";

type CatalogProps = {
  actions: ProductActions;
  /** Выбранная категория, если в фильтре отмечена ровно одна. */
  category?: Category;
  list: ProductList;
  categories: Category[];
  filters: CatalogFilters;
  collections: Collection[];
  view: CatalogView;
  search: string;
};

/** Страница каталога: шапка с сортировкой, фильтры, подборки, найденные товары и страницы. */
const Catalog = ({ list, category, categories, filters, collections, view, search, actions }: CatalogProps) => {
  const nothingFound = list.total === 0;
  const pages = Math.ceil(list.total / CATALOG_PAGE_SIZE);
  const foundText = `Найдено: ${list.total} ${plural(list.total, ["товар", "товара", "товаров"])}`;
  const searchText = search ? ` по запросу «${search}»` : "";

  return (
    <CatalogParamsProvider>
      <section className={styles.catalog}>
        <CatalogHeading category={category}>
          <div className={styles.sort}>
            <span className={styles.sortLabel}>Сортировка</span>
            <SortSelect />
          </div>
        </CatalogHeading>

        <div className={styles.body}>
          <Filters className={styles.filters} categories={categories} filters={filters} />

          <CatalogResults className={styles.results}>
            {collections.length > 0 && <CatalogCollections collections={collections} />}

            <div className={styles.toolbar}>
              <SearchFilter className={styles.search} />
              <ViewToggle view={view} />
            </div>

            <p className={styles.found}>
              {foundText}
              {searchText}
            </p>

            {nothingFound && (
              <div className={styles.empty}>
                <p className={styles.emptyText}>
                  Под выбранные условия ничего не нашлось. Попробуйте изменить фильтры.
                </p>
                <Button href={CATALOG_PATH}>Сбросить фильтры</Button>
              </div>
            )}

            <ul className={cn(styles.grid, view === "list" && styles.list)}>
              {list.products.map((product) => (
                <li key={product.id}>
                  <ProductCard product={product} view={view} actions={actions} />
                </li>
              ))}
            </ul>

            <CatalogPagination className={styles.pagination} pages={pages} />
          </CatalogResults>
        </div>
      </section>
    </CatalogParamsProvider>
  );
};

export default Catalog;
