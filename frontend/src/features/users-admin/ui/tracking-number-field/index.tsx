import { useState, type FormEvent } from "react";
import Button from "@/shared/ui/button";
import TextField from "@/shared/ui/text-field";
import styles from "./style.module.scss";

type TrackingNumberFieldProps = {
  value: string;
  pending: boolean;
  onSave: (trackingNumber: string) => void;
};

/** Поле трек-номера заказа. Кнопка активна, только когда номер изменён. */
const TrackingNumberField = ({ value, pending, onSave }: TrackingNumberFieldProps) => {
  const [draft, setDraft] = useState(value);
  const trackingNumber = draft.trim();
  const canSave = !pending && trackingNumber !== "" && trackingNumber !== value;

  const handleSubmit = (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    if (canSave) onSave(trackingNumber);
  };

  return (
    <form className={styles.form} inert={pending} onSubmit={handleSubmit}>
      <TextField label="Трек-номер" value={draft} maxLength={100} onChange={setDraft} />
      <Button type="submit" variant="outline" disabled={!canSave}>
        Сохранить трек-номер
      </Button>
    </form>
  );
};

export default TrackingNumberField;
