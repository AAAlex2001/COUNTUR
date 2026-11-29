import type { ReactNode } from "react";
import { CATALOG_PATH, type Category } from "@/entities/product";
import Breadcrumbs from "@/shared/ui/breadcrumbs";
import styles from "./style.module.scss";

type CatalogHeadingProps = {
  category?: Category;
  children?: ReactNode;
};

/** Шапка каталога: хлебные крошки с выбранной категорией, заголовок и место под сортировку справа. */
const CatalogHeading = ({ category, children }: CatalogHeadingProps) => {
  const crumbs = category
    ? [{ label: "Главная", href: "/" }, { label: "Каталог", href: CATALOG_PATH }, { label: category.name }]
    : [{ label: "Главная", href: "/" }, { label: "Каталог" }];

  return (
    <>
      <Breadcrumbs items={crumbs} />

      <div className={styles.header}>
        <div className={styles.titles}>
          <h1 className={styles.title}>Каталог комплектующих</h1>
          <p className={styles.subtitle}>Всё необходимое для производительной сборки</p>
        </div>

        {children}
      </div>

      <hr className={styles.divider} />
    </>
  );
};

export default CatalogHeading;
