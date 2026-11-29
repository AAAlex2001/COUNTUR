import styles from "./style.module.scss";

export type Requisite = {
  label: string;
  value: string;
  href?: string;
};

type RequisitesCardProps = {
  title: string;
  items: Requisite[];
  note?: string;
};

/** Карточка реквизитов: подпись и значение в столбик, ссылочные значения голубые. */
const RequisitesCard = ({ title, items, note }: RequisitesCardProps) => (
  <div className={styles.card}>
    {title && <p className={styles.title}>{title}</p>}

    <dl className={styles.list}>
      {items.map((item) => (
        <div className={styles.item} key={item.label}>
          <dt className={styles.label}>{item.label}</dt>
          <dd className={styles.value}>
            {item.href ? (
              <a className={styles.link} href={item.href}>
                {item.value}
              </a>
            ) : (
              item.value
            )}
          </dd>
        </div>
      ))}
    </dl>

    {note && <p className={styles.note}>{note}</p>}
  </div>
);

export default RequisitesCard;
