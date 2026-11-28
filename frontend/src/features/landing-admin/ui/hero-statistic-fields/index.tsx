import type { HeroStatistic } from "@/entities/landing";
import Button from "@/shared/ui/button";
import Field from "@/shared/ui/field";
import FieldGrid from "@/shared/ui/field-grid";
import Input from "@/shared/ui/input";
import styles from "./style.module.scss";

type HeroStatisticFieldsProps = {
  statistics: HeroStatistic[];
  canAdd: boolean;
  onAdd: () => void;
  onChange: (index: number, fields: Partial<HeroStatistic>) => void;
  onRemove: (index: number) => void;
};

/** Редактирует значения и подписи показателей в порядке показа. */
const HeroStatisticFields = ({ statistics, canAdd, onAdd, onChange, onRemove }: HeroStatisticFieldsProps) => {
  return (
    <section className={styles.statistics}>
      <h3 className={styles.title}>Показатели</h3>
      {statistics.map((statistic, index) => (
        <div className={styles.statistic} key={index}>
          <FieldGrid>
            <Field label="Значение">
              <Input
                ariaLabel={`Значение показателя ${index + 1}`}
                maxLength={40}
                value={statistic.value}
                onChange={(value) => onChange(index, { value })}
              />
            </Field>
            <Field label="Подпись">
              <Input
                ariaLabel={`Подпись показателя ${index + 1}`}
                maxLength={60}
                value={statistic.label}
                onChange={(label) => onChange(index, { label })}
              />
            </Field>
          </FieldGrid>
          <Button className={styles.action} variant="ghost" size="sm" onClick={() => onRemove(index)}>
            Удалить показатель
          </Button>
        </div>
      ))}

      <Button
        className={styles.action}
        variant="outline"
        disabled={!canAdd}
        onClick={onAdd}
      >
        Добавить показатель
      </Button>
    </section>
  );
};

export default HeroStatisticFields;
