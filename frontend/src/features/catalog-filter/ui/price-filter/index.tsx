"use client";

import Input from "@/shared/ui/input";
import RangeSlider from "@/shared/ui/range-slider";
import { usePriceFilter } from "../../model/use-price-filter";
import FilterGroup from "../filter-group";
import styles from "./style.module.scss";

const SLIDER_STEP = 10;

type PriceFilterProps = {
  min: number;
  max: number;
};

/** Фильтр по цене: поля «от» и «до» и ползунок между границами каталога. */
const PriceFilter = ({ min, max }: PriceFilterProps) => {
  const { low, high, range, changeLow, changeHigh, apply, slide } = usePriceFilter(min, max);

  return (
    <FilterGroup title="Цена, ₽">
      <div className={styles.inputs}>
        <Input
          className={styles.input}
          size="sm"
          prefix="от"
          inputMode="numeric"
          ariaLabel="Цена от"
          value={low}
          onChange={changeLow}
          onBlur={apply}
        />
        <Input
          className={styles.input}
          size="sm"
          prefix="до"
          inputMode="numeric"
          ariaLabel="Цена до"
          value={high}
          onChange={changeHigh}
          onBlur={apply}
        />
      </div>

      <RangeSlider
        min={min}
        max={max}
        step={SLIDER_STEP}
        value={range}
        onChange={slide}
        onCommit={apply}
      />
    </FilterGroup>
  );
};

export default PriceFilter;
