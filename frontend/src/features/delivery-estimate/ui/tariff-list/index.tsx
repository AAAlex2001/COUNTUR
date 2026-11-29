import type { DeliveryTariff } from "@/entities/delivery";
import { formatRub } from "@/shared/lib/money";
import styles from "./style.module.scss";

type TariffListProps = {
  tariffs: DeliveryTariff[];
};

/** Тарифы доставки карточкой: слева название и срок, справа цена. */
const TariffList = ({ tariffs }: TariffListProps) => (
  <ul className={styles.list} aria-label="Тарифы доставки">
    {tariffs.map((tariff, index) => (
      <li className={styles.tariff} key={`${tariff.tariff_code}-${index}`}>
        <span className={styles.name}>{tariff.tariff_name}</span>
        <span className={styles.price}>{formatRub(tariff.delivery_sum)}</span>
        <span className={styles.period}>
          {tariff.period_min}–{tariff.period_max} дн.
        </span>
      </li>
    ))}
  </ul>
);

export default TariffList;
