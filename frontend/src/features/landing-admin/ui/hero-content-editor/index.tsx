"use client";

import type { FormEvent } from "react";
import Button from "@/shared/ui/button";
import Checkbox from "@/shared/ui/checkbox";
import Loader from "@/shared/ui/loader";
import Panel from "@/shared/ui/panel";
import { useHeroContent } from "../../model/use-hero-content";
import HeroTextFields from "../hero-text-fields";
import HeroStatisticFields from "../hero-statistic-fields";
import styles from "./style.module.scss";

/** Редактирует тексты, показатели и видимость первого экрана. */
const HeroContentEditor = () => {
  const {
    fields,
    failed,
    saving,
    canAddStatistic,
    retry,
    change,
    changeStatistic,
    removeStatistic,
    addStatistic,
    save,
  } = useHeroContent();

  const handleSubmit = (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    void save();
  };

  if (!fields) {
    return (
      <Panel title="Тексты первого экрана">
        {failed && <p className={styles.hint}>Не удалось загрузить тексты первого экрана.</p>}
        {failed ? <Button onClick={retry}>Повторить загрузку</Button> : <Loader />}
      </Panel>
    );
  }

  return (
    <Panel title="Тексты первого экрана">
      <form className={styles.form} onSubmit={handleSubmit}>
        <fieldset className={styles.fields} disabled={saving}>
          <Checkbox
            checked={fields.is_visible}
            onChange={(isVisible) => change({ is_visible: isVisible })}
          >
            Показывать первый экран на главной
          </Checkbox>
          <p className={styles.hint}>Очистите поле, чтобы скрыть его текст на сайте.</p>

          <HeroTextFields content={fields} onChange={change} />

          <HeroStatisticFields
            statistics={fields.statistics}
            canAdd={canAddStatistic}
            onAdd={addStatistic}
            onChange={changeStatistic}
            onRemove={removeStatistic}
          />
        </fieldset>

        <Button className={styles.submit} type="submit" loading={saving}>
          Сохранить первый экран
        </Button>
      </form>
    </Panel>
  );
};

export default HeroContentEditor;
