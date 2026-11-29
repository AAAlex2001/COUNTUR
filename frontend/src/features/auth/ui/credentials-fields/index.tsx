import Field from "@/shared/ui/field";
import { EyeIcon, EyeOffIcon } from "@/shared/ui/icons";
import Input from "@/shared/ui/input";
import type { AuthFields, AuthTab } from "../../model/types";
import styles from "./style.module.scss";

type CredentialsFieldsProps = {
  tab: AuthTab;
  fields: AuthFields;
  showPassword: boolean;
  onChange: (changes: Partial<AuthFields>) => void;
  onTogglePassword: () => void;
};

/** Поля выбранной формы: вход — email и пароль, регистрация — ещё имя и подтверждение пароля. */
const CredentialsFields = ({ tab, fields, showPassword, onChange, onTogglePassword }: CredentialsFieldsProps) => {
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
    <div className={styles.fields}>
      {register && (
        <Field label="Имя *" plain>
          <Input
            className={styles.control}
            size="lg"
            ariaLabel="Имя"
            placeholder="Как к вам обращаться"
            autoComplete="name"
            maxLength={100}
            value={fields.name}
            onChange={(name) => onChange({ name })}
          />
        </Field>
      )}

      <Field label="Email *" plain>
        <Input
          className={styles.control}
          size="lg"
          type="email"
          ariaLabel="Email"
          placeholder="example@mail.ru"
          autoComplete="email"
          maxLength={254}
          value={fields.email}
          onChange={(email) => onChange({ email })}
        />
      </Field>

      <Field label="Пароль *" plain hint={register ? "Не менее 8 символов, включая буквы и цифры." : undefined}>
        <Input
          className={styles.control}
          size="lg"
          type={passwordType}
          ariaLabel="Пароль"
          placeholder={register ? "Придумайте пароль" : "Ваш пароль"}
          autoComplete={register ? "new-password" : "current-password"}
          maxLength={128}
          value={fields.password}
          onChange={(password) => onChange({ password })}
          suffix={toggle}
        />
      </Field>

      {register && (
        <Field label="Подтверждение пароля *" plain>
          <Input
            className={styles.control}
            size="lg"
            type={passwordType}
            ariaLabel="Подтверждение пароля"
            placeholder="Повторите пароль"
            autoComplete="new-password"
            maxLength={128}
            value={fields.confirm}
            onChange={(confirm) => onChange({ confirm })}
            suffix={toggle}
          />
        </Field>
      )}
    </div>
  );
};

export default CredentialsFields;
