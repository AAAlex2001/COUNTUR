import cn from "classnames";
import type { ChangeEvent } from "react";
import styles from "./style.module.scss";

export type Range = [low: number, high: number];

type RangeSliderProps = {
  min: number;
  max: number;
  value: Range;
  onChange: (value: Range) => void;
  onCommit: () => void;
  step?: number;
  className?: string;
};

/** Ползунок диапазона с двумя ручками. onCommit срабатывает, когда ручку отпустили. */
const RangeSlider = ({
  min,
  max,
  value,
  onChange,
  onCommit,
  step = 1,
  className,
}: RangeSliderProps) => {
  const [low, high] = value;
  const span = max > min ? max - min : 1;
  const left = `${((low - min) / span) * 100}%`;
  const width = `${((high - low) / span) * 100}%`;
  // Обе ручки у правого края: левую поднимаем наверх, иначе её не сдвинуть.
  const lowOnTop = low === max;

  /** Левая ручка не заходит за правую. */
  const changeLow = (event: ChangeEvent<HTMLInputElement>) =>
    onChange([Math.min(event.currentTarget.valueAsNumber, high), high]);

  /** Правая ручка не заходит за левую. */
  const changeHigh = (event: ChangeEvent<HTMLInputElement>) =>
    onChange([low, Math.max(event.currentTarget.valueAsNumber, low)]);

  return (
    <div className={cn(styles.slider, className)} onPointerUp={onCommit} onKeyUp={onCommit} onBlur={onCommit}>
      <div className={styles.track}>
        <div className={styles.fill} style={{ left, width }} />
      </div>

      <input
        className={cn(styles.thumb, lowOnTop && styles.front)}
        type="range"
        min={min}
        max={max}
        step={step}
        value={low}
        aria-label="От"
        onChange={changeLow}
      />
      <input
        className={styles.thumb}
        type="range"
        min={min}
        max={max}
        step={step}
        value={high}
        aria-label="До"
        onChange={changeHigh}
      />
    </div>
  );
};

export default RangeSlider;
