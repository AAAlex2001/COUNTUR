"use client";

import type { FormEvent } from "react";
import Button from "@/shared/ui/button";
import Field from "@/shared/ui/field";
import Input from "@/shared/ui/input";
import SectionHeading from "@/shared/ui/section-heading";
import { PARCEL_FIELDS } from "../../config/parcel-fields";
import { useDeliveryEstimate } from "../../model/use-delivery-estimate";
import TariffList from "../tariff-list";
import styles from "./style.module.scss";

const CITY_LABEL = "Город получения";
const POSTAL_CODE_LABEL = "Почтовый индекс";
const POSTAL_CODE_HINT = "Нужен, если городов с таким названием несколько";

/** Форма расчёта доставки: город, вес и размеры посылки, под ней — найденные тарифы. */
const EstimateForm = () => {
  const { state, change, calculate } = useDeliveryEstimate();
  const { fields, tariffs, pending } = state;

  /** Отправить форму без перезагрузки страницы. */
  const handleSubmit = (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    calculate();
  };

  return (
    <form className={styles.form} noValidate onSubmit={handleSubmit}>
      <SectionHeading title="Расчёт доставки СДЭК" />

      <fieldset className={styles.fields} disabled={pending} aria-label="Параметры доставки">
        <Field label={CITY_LABEL} plain>
          <Input
            ariaLabel={CITY_LABEL}
            maxLength={120}
            value={fields.city}
            onChange={(city) => change({ city })}
          />
        </Field>

        <Field label={POSTAL_CODE_LABEL} hint={POSTAL_CODE_HINT} plain>
          <Input
            ariaLabel={POSTAL_CODE_LABEL}
            inputMode="numeric"
            maxLength={6}
            value={fields.postalCode}
            onChange={(postalCode) => change({ postalCode })}
          />
        </Field>

        {PARCEL_FIELDS.map(({ name, label, max }) => (
          <Field key={name} label={label} plain>
            <Input
              type="number"
              inputMode="numeric"
              ariaLabel={label}
              min={1}
              max={max}
              value={fields[name]}
              onChange={(value) => change({ [name]: value })}
            />
          </Field>
        ))}
      </fieldset>

      <Button type="submit" loading={pending}>Рассчитать доставку</Button>
      {tariffs.length > 0 && <TariffList tariffs={tariffs} />}
    </form>
  );
};

export default EstimateForm;
