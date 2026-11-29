"use client";

import type { FormEvent } from "react";
import type { AdminCollection } from "@/entities/collection";
import Button from "@/shared/ui/button";
import Checkbox from "@/shared/ui/checkbox";
import Field from "@/shared/ui/field";
import FieldGrid from "@/shared/ui/field-grid";
import Input from "@/shared/ui/input";
import Panel from "@/shared/ui/panel";
import Textarea from "@/shared/ui/textarea";
import { useCollectionForm } from "../../model/use-collection-form";
import CollectionProducts from "../collection-products";
import styles from "./style.module.scss";

type CollectionFormProps = {
  collection: AdminCollection | null;
  onSaved: (collection: AdminCollection) => void;
};

/** Форма подборки: название, описание, где показывать и состав. */
const CollectionForm = ({ collection, onSaved }: CollectionFormProps) => {
  const { state, errors, change, addProduct, removeProduct, save } = useCollectionForm(collection, onSaved);
  const { fields } = state;

  const handleSubmit = (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    save();
  };

  return (
    <form className={styles.form} inert={state.pending} onSubmit={handleSubmit}>
      <Panel title="Основное">
        <FieldGrid>
          <Field label="Название" error={errors.title} wide>
            <Input
              ariaLabel="Название"
              maxLength={150}
              value={fields.title}
              onChange={(title) => change({ title })}
            />
          </Field>

          <Field label="Описание" hint="Короткая строка под заголовком блока" wide>
            <Textarea
              ariaLabel="Описание"
              rows={2}
              maxLength={300}
              value={fields.description}
              onChange={(description) => change({ description })}
            />
          </Field>

          <Field label="Порядок" hint="Чем меньше число, тем выше подборка" error={errors.sortOrder}>
            <Input
              ariaLabel="Порядок"
              inputMode="numeric"
              value={fields.sortOrder}
              onChange={(sortOrder) => change({ sortOrder })}
            />
          </Field>
        </FieldGrid>

        <div className={styles.flags}>
          <Checkbox checked={fields.showOnHome} onChange={(showOnHome) => change({ showOnHome })}>
            Показывать на главной
          </Checkbox>
          <Checkbox
            checked={fields.showInCatalog}
            onChange={(showInCatalog) => change({ showInCatalog })}
          >
            Показывать в каталоге
          </Checkbox>
          <Checkbox checked={fields.isActive} onChange={(isActive) => change({ isActive })}>
            Подборка включена
          </Checkbox>
        </div>
      </Panel>

      <CollectionProducts products={fields.products} onAdd={addProduct} onRemove={removeProduct} />

      <Button className={styles.submit} type="submit" loading={state.pending}>
        {collection ? "Сохранить" : "Создать подборку"}
      </Button>
    </form>
  );
};

export default CollectionForm;
