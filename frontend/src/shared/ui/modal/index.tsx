"use client";

import type { ReactNode } from "react";
import CloseButton from "@/shared/ui/close-button";
import Dialog from "@/shared/ui/dialog";
import styles from "./style.module.scss";

type ModalProps = {
  open: boolean;
  pending?: boolean;
  onClose: () => void;
  title: string;
  children: ReactNode;
  footer?: ReactNode;
};

/** Модальное окно с заголовком, крестиком, содержимым и необязательным низом с кнопками. */
const Modal = ({ open, pending, onClose, title, children, footer }: ModalProps) => (
  <Dialog open={open} pending={pending} onClose={onClose} ariaLabel={title} className={styles.modal}>
    <div className={styles.head}>
      <p className={styles.title}>{title}</p>
      <CloseButton disabled={pending} onClick={onClose} />
    </div>

    <div className={styles.body}>{children}</div>

    {footer && <div className={styles.footer}>{footer}</div>}
  </Dialog>
);

export default Modal;
