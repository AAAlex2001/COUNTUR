"use client";

import { useUserOrders } from "../../model/use-user-orders";
import OrderCard from "../order-card";
import PagedPanel from "../paged-panel";

type UserOrdersProps = {
  userId: number;
};

/** Заказы покупателя с листанием и сменой статусов. */
const UserOrders = ({ userId }: UserOrdersProps) => {
  const { state, items, pages, openPage, savingIds, save } = useUserOrders(userId);

  return (
    <PagedPanel
      title="Заказы"
      unit={["заказ", "заказа", "заказов"]}
      empty="Покупатель ещё ничего не заказывал."
      state={state}
      pages={pages}
      onPage={openPage}
    >
      {items.map((order) => (
        <OrderCard
          key={order.id}
          order={order}
          pending={savingIds.includes(order.id)}
          onSave={(changes) => save(order.id, changes)}
        />
      ))}
    </PagedPanel>
  );
};

export default UserOrders;
