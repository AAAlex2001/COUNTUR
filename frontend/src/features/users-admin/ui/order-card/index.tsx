import cn from "classnames";
import { OrderStatusBadge, orderItemCount, orderNumber, type Order, type OrderChanges } from "@/entities/order";
import { formatShortDate } from "@/shared/lib/date";
import { formatRub } from "@/shared/lib/money";
import { plural } from "@/shared/lib/text";
import OrderControls from "../order-controls";
import ProductRow from "../product-row";
import styles from "./style.module.scss";

type OrderCardProps = {
  order: Order;
  pending: boolean;
  onSave: (changes: OrderChanges) => void;
};

/** Заказ покупателя: номер, дата, статус, сумма, товары и управление статусами. */
const OrderCard = ({ order, pending, onSave }: OrderCardProps) => {
  const count = orderItemCount(order);

  return (
    <li className={cn(styles.order, pending && styles.pending)}>
      <div className={styles.header}>
        <div className={styles.meta}>
          <span className={styles.number}>{orderNumber(order.id)}</span>
          <span className={styles.date}>
            {formatShortDate(order.created_at)} · {count} {plural(count, ["товар", "товара", "товаров"])}
          </span>
        </div>
        <OrderStatusBadge status={order.status} />
        <span className={styles.sum}>{formatRub(order.total)}</span>
      </div>

      <ul className={styles.items}>
        {order.items.map((item, index) => (
          <ProductRow
            key={index}
            image={item.image_url}
            name={item.product_name}
            meta={`${item.quantity} × ${formatRub(item.price)}`}
            price={item.subtotal}
          />
        ))}
      </ul>

      <OrderControls order={order} pending={pending} onSave={onSave} />
    </li>
  );
};

export default OrderCard;
