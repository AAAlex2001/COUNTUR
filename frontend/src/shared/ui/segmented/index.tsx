import cn from "classnames";
import type { ReactNode } from "react";
import styles from "./style.module.scss";

type SegmentedProps = {
  children: ReactNode;
};

/** Рамка переключателя: внутри стоят кнопки Segment. */
const Segmented = ({ children }: SegmentedProps) => <div className={styles.segmented}>{children}</div>;

type SegmentProps = {
  active: boolean;
  onClick: () => void;
  children: ReactNode;
};

/** Вариант переключателя: выбранный подсвечен и отмечен aria-pressed. */
export const Segment = ({ active, onClick, children }: SegmentProps) => (
  <button
    type="button"
    aria-pressed={active}
    className={cn(styles.option, active && styles.active)}
    onClick={onClick}
  >
    {children}
  </button>
);

export default Segmented;
