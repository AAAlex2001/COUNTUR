import type { DeliveryTariff } from "@/entities/delivery";
import { formatRub } from "@/shared/lib/money";

type TariffListProps = {
  tariffs: DeliveryTariff[];
};

/** Список тарифов доставки: название, цена и срок. */
const TariffList = ({ tariffs }: TariffListProps) => (
  <ul>
    {tariffs.map((tariff, index) => (
      <li key={`${tariff.tariff_code}-${index}`}>
        {tariff.tariff_name} — {formatRub(tariff.delivery_sum)}, {tariff.period_min}–{tariff.period_max} дн.
      </li>
    ))}
  </ul>
);

export default TariffList;
