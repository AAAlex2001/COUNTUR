import type { ComponentProps, ReactNode } from "react";
import { EyeIcon, EyeOffIcon } from "@/shared/ui/icons";
import Input from "@/shared/ui/input";
import type { AuthFields, AuthTab } from "../../model/types";
import styles from "./style.module.scss";

type AuthInputProps = ComponentProps<typeof Input> & {
  label: string;
  hint?: ReactNode;
};

/** Показывает обязательное поле формы аккаунта. */
function AuthInput({ label, hint, ...props }: AuthInputProps) {
  return (
    <div className={styles.field}>
      <span className={styles.label}>{label} *</span>
      <Input className={styles.control} size="lg" ariaLabel={label} {...props} />
      {hint && <span className={styles.hint}>{hint}</span>}
    </div>
  );
}

type CredentialsFieldsProps = {
  tab: AuthTab;
  fields: AuthFields;
  showPassword: boolean;
  onChange: (changes: Partial<AuthFields>) => void;
  onTogglePassword: () => void;
};

/** Показывает поля выбранной формы входа или регистрации. */
export function CredentialsFields({ tab, fields, showPassword, onChange, onTogglePassword }: CredentialsFieldsProps) {
  const register = tab === "register";
  const passwordType = showPassword ? "text" : "password";
  const toggle = (
    <button
      type="button"
      className={styles.eye}
      aria-label={showPassword ? "Скрыть пароль" : "Показать пароль"}
      onClick={onTogglePassword}
    >
      {showPassword ? <EyeOffIcon /> : <EyeIcon />}
    </button>
  );

  return (
    <>
      {register && (
        <AuthInput
          label="Имя"
          placeholder="Как к вам обращаться"
          autoComplete="name"
          maxLength={100}
          value={fields.name}
          onChange={(name) => onChange({ name })}
        />
      )}

      <AuthInput
        label="Email"
        type="email"
        placeholder="example@mail.ru"
        autoComplete="email"
        maxLength={254}
        value={fields.email}
        onChange={(email) => onChange({ email })}
      />

      <AuthInput
        label="Пароль"
        type={passwordType}
        placeholder={register ? "Придумайте пароль" : "Ваш пароль"}
        autoComplete={register ? "new-password" : "current-password"}
        maxLength={128}
        value={fields.password}
        onChange={(password) => onChange({ password })}
        suffix={toggle}
        hint={register && "Не менее 8 символов, включая буквы и цифры."}
      />

      {register && (
        <AuthInput
          label="Подтверждение пароля"
          type={passwordType}
          placeholder="Повторите пароль"
          autoComplete="new-password"
          maxLength={128}
          value={fields.confirm}
          onChange={(confirm) => onChange({ confirm })}
          suffix={toggle}
        />
      )}
    </>
  );
}
