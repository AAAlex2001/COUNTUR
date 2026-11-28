"use client";

import Button from "@/shared/ui/button";
import Field from "@/shared/ui/field";
import Input from "@/shared/ui/input";
import SectionHeading from "@/shared/ui/section-heading";
import { PARCEL_FIELDS } from "../../config/parcel-fields";
import { useDeliveryEstimate } from "../../model/use-delivery-estimate";
import TariffList from "../tariff-list";
import styles from "./style.module.scss";

const CITY_LABEL = "Город или почтовый индекс получения";

/** Форма расчёта доставки. */
export default function EstimateForm() {
  const { pending, tariffs, submit, clearTariffs } = useDeliveryEstimate();

  return (
    <form className={styles.form} noValidate onSubmit={submit} onChange={clearTariffs}>
      <SectionHeading title="Расчёт доставки СДЭК" />

      <fieldset className={styles.fields} disabled={pending} aria-label="Параметры доставки">
        <Field label={CITY_LABEL} plain>
          <Input name="city" ariaLabel={CITY_LABEL} required minLength={2} maxLength={120} />
        </Field>

        {PARCEL_FIELDS.map(({ name, label, max }) => (
          <Field key={name} label={label} plain>
            <Input type="number" name={name} ariaLabel={label} required min={1} max={max} />
          </Field>
        ))}
      </fieldset>

      <Button type="submit" loading={pending}>Рассчитать доставку</Button>
      {tariffs.length > 0 && <TariffList tariffs={tariffs} />}
    </form>
  );
}
