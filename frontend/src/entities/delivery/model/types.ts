/** Посылка для расчёта доставки: город, почтовый индекс (можно пустой), вес в граммах и размеры в сантиметрах. */
export type Shipment = {
  city: string;
  postal_code: string;
  weight: number;
  length: number;
  width: number;
  height: number;
};

/** Тариф доставки: цена и срок в днях. */
export type DeliveryTariff = {
  tariff_code: number;
  tariff_name: string;
  delivery_sum: number;
  period_min: number;
  period_max: number;
};

/** Настроен ли расчёт доставки на сервере. */
export type DeliveryAvailability = {
  available: boolean;
};
