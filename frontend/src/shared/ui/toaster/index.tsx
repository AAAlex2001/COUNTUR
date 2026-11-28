"use client";

import cn from "classnames";
import { createContext, useContext, useReducer, type ReactNode } from "react";
import styles from "./style.module.scss";

type ToastMessage = {
  text: string;
  tone?: "success" | "error";
};

type ToastState = {
  id: number;
  message: ToastMessage | null;
};

const ToastContext = createContext<(message: ToastMessage) => void>(() => undefined);

/** Начать анимацию заново при каждом сообщении. */
function nextToast(state: ToastState, message: ToastMessage | null): ToastState {
  return { id: state.id + 1, message };
}

/** Разместить уведомление под шапкой, в том числе поверх диалога. */
function showPopover(element: HTMLDivElement | null) {
  if (!element) return;

  const header = document.querySelector("header");
  const top = header?.getBoundingClientRect().bottom ?? 0;
  element.style.top = `${top + 15}px`;
  element.showPopover?.();
}

/** Показать последнее уведомление и закрыть его после анимации. */
export function ToastProvider({ children }: { children: ReactNode }) {
  const [toast, show] = useReducer(nextToast, { id: 0, message: null });
  const { message } = toast;
  const tone = message?.tone ?? "success";

  return (
    <ToastContext.Provider value={show}>
      {children}

      {message && (
        <div
          key={toast.id}
          ref={showPopover}
          popover="manual"
          className={cn(styles.toast, styles[tone])}
          role="status"
          onAnimationEnd={() => show(null)}
        >
          <span className={styles.icon}>{tone === "success" ? "✓" : "!"}</span>
          <p className={styles.text}>{message.text}</p>
          <span className={styles.timer} />
        </div>
      )}
    </ToastContext.Provider>
  );
}

/** Получить функцию показа уведомлений. */
export const useToast = () => useContext(ToastContext);
