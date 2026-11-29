"use client";

import { useState } from "react";
import type { Heading } from "../../lib/headings";
import styles from "./style.module.scss";

type TocProps = {
  headings: Heading[];
};

/** Номер раздела в оглавлении: 01, 02… */
const sectionNumber = (index: number) => String(index + 1).padStart(2, "0");

/** Оглавление документа: нумерованные ссылки на разделы, выбранный подсвечен. */
const Toc = ({ headings }: TocProps) => {
  const [active, setActive] = useState(headings[0]?.id);

  return (
    <nav className={styles.toc} aria-label="Содержание">
      <p className={styles.title}>Содержание</p>

      {headings.map((heading, index) => (
        <a
          key={heading.id}
          className={styles.item}
          aria-current={heading.id === active ? "location" : undefined}
          href={`#${heading.id}`}
          onClick={() => setActive(heading.id)}
        >
          <span className={styles.number}>{sectionNumber(index)}</span>
          <span className={styles.label}>{heading.title}</span>
        </a>
      ))}
    </nav>
  );
};

export default Toc;
