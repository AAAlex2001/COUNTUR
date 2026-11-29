import Field from "@/shared/ui/field";
import Input from "@/shared/ui/input";
import Textarea from "@/shared/ui/textarea";

type TextFieldProps = {
  label: string;
  value: string;
  maxLength: number;
  onChange: (value: string) => void;
  type?: "email" | "tel" | "textarea";
  hint?: string;
  rows?: number;
};

/** Поле формы с подписью: однострочное или textarea на всю ширину сетки. */
const TextField = ({ label, value, maxLength, onChange, type, hint, rows = 3 }: TextFieldProps) => {
  const isTextarea = type === "textarea";

  return (
    <Field label={label} hint={hint} wide={isTextarea}>
      {isTextarea && (
        <Textarea ariaLabel={label} value={value} maxLength={maxLength} rows={rows} onChange={onChange} />
      )}
      {!isTextarea && (
        <Input ariaLabel={label} value={value} maxLength={maxLength} type={type} onChange={onChange} />
      )}
    </Field>
  );
};

export default TextField;
