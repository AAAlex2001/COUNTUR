import cn from "classnames";
import { ChevronDownIcon } from "@/shared/ui/icons";
import styles from "./style.module.scss";

type DropdownProps = {
  label: string;
  value: string;
  options: { value: string; label: string }[];
  onChange: (value: string) => void;
  className?: string;
};

/** Нативный select с серым шевроном справа: выбрать одно значение из списка. */
const Dropdown = ({ label, value, options, onChange, className }: DropdownProps) => (
  <span className={cn(styles.dropdown, className)}>
    <select
      className={styles.select}
      aria-label={label}
      value={value}
      onChange={(event) => onChange(event.currentTarget.value)}
    >
      <option hidden disabled value="">Выберите значение</option>
      {options.map((option) => (
        <option key={option.value} value={option.value}>{option.label}</option>
      ))}
    </select>

    <ChevronDownIcon className={styles.chevron} />
  </span>
);

export default Dropdown;
