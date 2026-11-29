import {
  ORDER_STATUS_LABELS,
  PAYMENT_STATUS_LABELS,
  type Order,
  type OrderChanges,
  type OrderStatus,
  type PaymentStatus,
} from "@/entities/order";
import Dropdown from "@/shared/ui/dropdown";
import TrackingNumberField from "../tracking-number-field";
import styles from "./style.module.scss";

const ORDER_OPTIONS = Object.entries(ORDER_STATUS_LABELS).map(([value, label]) => ({ value, label }));
const PAYMENT_OPTIONS = Object.entries(PAYMENT_STATUS_LABELS).map(([value, label]) => ({ value, label }));

type OrderControlsProps = {
  order: Order;
  pending: boolean;
  onSave: (changes: OrderChanges) => void;
};

/** Статус заказа, статус оплаты и трек-номер. Трек-номер нужен только доставке, кроме отменённых заказов. */
const OrderControls = ({ order, pending, onSave }: OrderControlsProps) => {
  const needsTracking = order.delivery_method !== "pickup" && order.status !== "canceled";

  return (
    <>
      <fieldset className={styles.controls} disabled={pending} aria-label="Статусы заказа">
        <div className={styles.control}>
          <span className={styles.label}>Статус заказа</span>
          <Dropdown
            className={styles.dropdown}
            label="Статус заказа"
            value={order.status}
            options={ORDER_OPTIONS}
            onChange={(status) => onSave({ status: status as OrderStatus })}
          />
        </div>
        <div className={styles.control}>
          <span className={styles.label}>Оплата</span>
          <Dropdown
            className={styles.dropdown}
            label="Оплата"
            value={order.payment_status}
            options={PAYMENT_OPTIONS}
            onChange={(status) => onSave({ payment_status: status as PaymentStatus })}
          />
        </div>
      </fieldset>

      {needsTracking && (
        <TrackingNumberField
          key={order.tracking_number}
          value={order.tracking_number ?? ""}
          pending={pending}
          onSave={(trackingNumber) => onSave({ tracking_number: trackingNumber })}
        />
      )}
    </>
  );
};

export default OrderControls;
