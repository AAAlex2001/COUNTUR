import { SITE_DOCUMENTS } from "@/shared/config/site";
import Breadcrumbs from "@/shared/ui/breadcrumbs";
import LinkList from "@/shared/ui/link-list";
import styles from "./style.module.scss";

/** Показать список документов магазина. */
const Documents = () => (
  <section className={styles.page}>
    <Breadcrumbs items={[{ label: "Главная", href: "/" }, { label: "Документы" }]} />

    <div className={styles.heading}>
      <p className={styles.eyebrow}>Покупателям</p>
      <h1 className={styles.title}>Документы магазина</h1>
    </div>

    <hr className={styles.divider} />

    <nav className={styles.card} aria-label="Документы магазина">
      <LinkList items={SITE_DOCUMENTS} />
    </nav>
  </section>
);

export default Documents;
