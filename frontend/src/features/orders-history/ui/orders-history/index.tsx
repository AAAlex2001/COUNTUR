"use client";

import cn from "classnames";
import type { Order } from "@/entities/order";
import { plural } from "@/shared/lib/text";
import Card from "@/shared/ui/card";
import Loader from "@/shared/ui/loader";
import { ORDERS_FILTERS, filterOrders } from "../../model/filters";
import type { OrdersFilter, OrdersState } from "../../model/types";
import OrderHistoryRow from "../order-history-row";
import styles from "./style.module.scss";

type OrdersHistoryProps = {
  orders: Order[];
  status: OrdersState["status"];
  filter: OrdersFilter;
  onFilterChange: (filter: OrdersFilter) => void;
};

/** История заказов покупателя с фильтром по статусу. */
const OrdersHistory = ({ orders, status, filter, onFilterChange }: OrdersHistoryProps) => {
  const visible = filterOrders(orders, filter);
  const total = orders.length;
  const empty = status === "ready" && total === 0;
  const options = ORDERS_FILTERS.map((option) => ({
    ...option,
    count: filterOrders(orders, option.value).length,
  }));

  return (
    <Card
      id="orders"
      title="История заказов"
      action={
        total > 0 && (
          <span className={styles.total}>
            {total} {plural(total, ["заказ", "заказа", "заказов"])}
          </span>
        )
      }
    >
      {status === "loading" && <Loader size="lg" />}

      {status === "error" && (
        <p role="alert">Не удалось загрузить заказы. Обновите страницу и попробуйте снова.</p>
      )}

      {empty && <p className={styles.empty}>Заказов пока нет — всё впереди.</p>}

      {total > 0 && (
        <>
          <div className={styles.filters}>
            {options.map((option) => (
              <button
                key={option.value}
                type="button"
                className={cn(styles.filter, option.value === filter && styles.active)}
                aria-pressed={option.value === filter}
                onClick={() => onFilterChange(option.value)}
              >
                {option.label}
                <span className={styles.count}>{option.count}</span>
              </button>
            ))}
          </div>

          <ul className={styles.list}>
            {visible.map((order) => <OrderHistoryRow key={order.id} order={order} />)}
          </ul>

          {visible.length === 0 && <p className={styles.empty}>Таких заказов нет.</p>}
        </>
      )}
    </Card>
  );
};

export default OrdersHistory;
