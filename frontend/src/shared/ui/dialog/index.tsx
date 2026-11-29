"use client";

import { useEffect, useRef, type ReactNode } from "react";
import cn from "classnames";
import styles from "./style.module.scss";

type DialogProps = {
  open: boolean;
  pending?: boolean;
  onClose: () => void;
  ariaLabel: string;
  className: string;
  children: ReactNode;
};

/** Дождаться подтверждённого действия перед закрытием окна. */
function keepOpen(event: Event) {
  event.preventDefault();
}

/**
 * Нативный модальный dialog: Escape и клик по фону закрывают его, на время pending окно не закрывается.
 * После закрытия браузер сам возвращает фокус на элемент, который открыл окно.
 */
const Dialog = ({ open, pending, onClose, ariaLabel, className, children }: DialogProps) => {
  const ref = useRef<HTMLDialogElement>(null);

  useEffect(() => {
    const dialog = ref.current;
    if (!dialog) return;

    dialog.oncancel = pending ? keepOpen : onClose;
    if (open && !dialog.open) dialog.showModal();
    if (!open && dialog.open) dialog.close();
  }, [open, pending, onClose]);

  return (
    <dialog
      ref={ref}
      className={styles.dialog}
      aria-label={ariaLabel}
      closedby={pending ? "none" : "closerequest"}
    >
      <div className={cn(styles.panel, className)}>{children}</div>
      <button
        className={styles.backdrop}
        type="button"
        tabIndex={-1}
        aria-label="Закрыть окно"
        disabled={pending}
        onClick={onClose}
      />
    </dialog>
  );
};

export default Dialog;
