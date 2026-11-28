import cn from "classnames";
import styles from "./style.module.scss";

type DropdownProps = {
  label: string;
  value: string;
  options: { value: string; label: string }[];
  onChange: (value: string) => void;
  className?: string;
};

/** Выбрать одно значение из списка. */
export default function Dropdown({ label, value, options, onChange, className }: DropdownProps) {
  return (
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
}
