import Link from "next/link";
import { CATALOG_PATH, categoryPath, type Category } from "@/entities/product";
import { ArrowUpRightIcon } from "@/shared/ui/icons";
import SectionHeading from "@/shared/ui/section-heading";
import { CATEGORY_ICONS, DEFAULT_CATEGORY_ICON } from "./data";
import styles from "./style.module.scss";

type CategoriesProps = {
  categories: Category[];
};

/** Блок главной «Выберите категорию»: карточка на каждую категорию каталога. */
const Categories = ({ categories }: CategoriesProps) => {
  const cards = categories.map((category) => ({
    id: category.id,
    name: category.name,
    href: categoryPath(category.slug),
    Icon: CATEGORY_ICONS[category.slug] ?? DEFAULT_CATEGORY_ICON,
  }));

  return (
    <section className={styles.categories}>
      <SectionHeading
        eyebrow="Каталог"
        title="Выберите категорию"
        actionLabel="Все категории"
        actionHref={CATALOG_PATH}
      />

      <ul className={styles.grid}>
        {cards.map(({ id, name, href, Icon }) => (
          <li key={id}>
            <Link className={styles.card} href={href}>
              <Icon className={styles.icon} />

              <span className={styles.row}>
                <span className={styles.name}>{name}</span>
                <ArrowUpRightIcon className={styles.arrow} />
              </span>
            </Link>
          </li>
        ))}
      </ul>
    </section>
  );
};

export default Categories;
