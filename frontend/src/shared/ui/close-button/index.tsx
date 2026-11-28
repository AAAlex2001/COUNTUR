import { CloseIcon } from "@/shared/ui/icons";
import styles from "./style.module.scss";

type CloseButtonProps = {
  onClick: () => void;
  ariaLabel?: string;
  disabled?: boolean;
};

/** Квадратная кнопка с крестиком для закрытия окон. */
const CloseButton = ({ onClick, ariaLabel = "Закрыть", disabled }: CloseButtonProps) => (
  <button type="button" className={styles.close} aria-label={ariaLabel} disabled={disabled} onClick={onClick}>
    <CloseIcon />
  </button>
);

export default CloseButton;
