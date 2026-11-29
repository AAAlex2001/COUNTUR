import cn from "classnames";
import styles from "./style.module.scss";

type DropdownProps = {
  label: string;
  value: string;
  options: { value: string; label: string }[];
  onChange: (value: string) => void;
  className?: string;
};

/** Нативный select: выбрать одно значение из списка. */
const Dropdown = ({ label, value, options, onChange, className }: DropdownProps) => (
  <select
    className={cn(styles.select, className)}
    aria-label={label}
    value={value}
    onChange={(event) => onChange(event.currentTarget.value)}
  >
    <option hidden disabled value="">Выберите значение</option>
    {options.map((option) => (
      <option key={option.value} value={option.value}>{option.label}</option>
    ))}
  </select>
);

export default Dropdown;
