import cn from "classnames";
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
  const span = max - min || 1;
  const left = `${((low - min) / span) * 100}%`;
  const width = `${((high - low) / span) * 100}%`;

  return (
    <div className={cn(styles.slider, className)} onPointerUp={onCommit} onKeyUp={onCommit} onBlur={onCommit}>
      <div className={styles.track}>
        <div className={styles.fill} style={{ left, width }} />
      </div>

      <input
        className={cn(styles.thumb, low === max && styles.front)}
        type="range"
        min={min}
        max={max}
        step={step}
        value={low}
        aria-label="От"
        onChange={(event) => onChange([Math.min(event.currentTarget.valueAsNumber, high), high])}
      />
      <input
        className={styles.thumb}
        type="range"
        min={min}
        max={max}
        step={step}
        value={high}
        aria-label="До"
        onChange={(event) => onChange([low, Math.max(event.currentTarget.valueAsNumber, low)])}
      />
    </div>
  );
};

export default RangeSlider;
