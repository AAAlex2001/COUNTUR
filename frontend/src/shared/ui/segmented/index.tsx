import cn from "classnames";
import type { ReactNode } from "react";
import styles from "./style.module.scss";

/** Сгруппировать кнопки переключателя. */
export default function Segmented({ children }: { children: ReactNode }) {
  return <div className={styles.segmented}>{children}</div>;
}

type SegmentProps = { active: boolean; onClick: () => void; children: ReactNode };

/** Показать выбранный вариант и обработать нажатие. */
export function Segment({ active, onClick, children }: SegmentProps) {
  return (
    <button
      type="button"
      aria-pressed={active}
      className={cn(styles.option, active && styles.active)}
      onClick={onClick}
    >
      {children}
    </button>
  );
}
