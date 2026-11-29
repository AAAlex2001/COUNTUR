/** Статус заказа. */
export type OrderStatus =
  | "new"
  | "confirmed"
  | "awaiting_payment"
  | "paid"
  | "shipped"
  | "completed"
  | "canceled";

/** Статус оплаты заказа. */
export type PaymentStatus = "unpaid" | "pending" | "paid" | "failed" | "refunded";

/** Способ получения заказа. */
export type DeliveryMethod = "courier" | "pickup_point" | "pickup";

/** Позиция заказа с ценой на момент оформления. */
export type OrderItem = {
  product_id: number | null;
  product_name: string;
  product_sku: string | null;
  image_url: string | null;
  price: string;
  quantity: number;
  subtotal: string;
};

/** Заказ покупателя: состав, сумма, контакты и статусы. */
export type Order = {
  id: number;
  status: OrderStatus;
  payment_status: PaymentStatus;
  customer_name: string;
  customer_phone: string;
  customer_email: string | null;
  delivery_method: DeliveryMethod;
  delivery_address: string | null;
  tracking_number: string | null;
  comment: string | null;
  items: OrderItem[];
  total: string;
  created_at: string;
};

/** Изменения заказа из админки. */
export type OrderChanges = {
  tracking_number?: string;
  status?: OrderStatus;
  payment_status?: PaymentStatus;
};

/** Страница заказов. */
export type OrderList = {
  orders: Order[];
  total: number;
};
