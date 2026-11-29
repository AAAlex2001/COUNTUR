import Link from "next/link";
import { ArrowRightIcon } from "@/shared/ui/icons";
import styles from "./style.module.scss";

type LinkListProps = {
  items: { label: string; href: string }[];
};

/** Список ссылок: текст слева, стрелки ровной колонкой у правого края. */
const LinkList = ({ items }: LinkListProps) => (
  <ul className={styles.list}>
    {items.map((item) => (
      <li key={item.href}>
        <Link className={styles.link} href={item.href}>
          <span className={styles.label}>{item.label}</span>
          <ArrowRightIcon className={styles.icon} />
        </Link>
      </li>
    ))}
  </ul>
);

export default LinkList;
