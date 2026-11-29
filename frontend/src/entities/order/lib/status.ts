/** Подписи статусов заказа. */
export const ORDER_STATUS_LABELS = {
  new: "Новый",
  confirmed: "Подтверждён",
  awaiting_payment: "Ждёт оплаты",
  paid: "Оплачен",
  shipped: "В пути",
  completed: "Получен",
  canceled: "Отменён",
};

/** Подписи статусов оплаты. */
export const PAYMENT_STATUS_LABELS = {
  unpaid: "Не оплачен",
  pending: "Ожидает оплаты",
  paid: "Оплачен",
  failed: "Ошибка оплаты",
  refunded: "Возврат",
};
