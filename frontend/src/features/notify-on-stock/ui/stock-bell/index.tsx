"use client";

import IconButton from "@/shared/ui/icon-button";
import { BellIcon } from "@/shared/ui/icons";
import { useStockNotification } from "../../model/use-stock-notification";

type StockBellProps = {
  productId: number;
  productName: string;
  size?: "lg" | "md";
};

/** Кнопка-колокольчик: подписывает на письмо о поступлении товара или отменяет подписку. */
const StockBell = ({ productId, productName, size = "lg" }: StockBellProps) => {
  const { pending, subscribed, toggle } = useStockNotification(productId);
  const label = subscribed ? "Отключить уведомление" : "Сообщить о поступлении";

  return (
    <IconButton
      ariaLabel={`${label}: ${productName}`}
      title={label}
      pressed={subscribed}
      tone="outline"
      size={size}
      loading={pending}
      onClick={toggle}
    >
      <BellIcon />
    </IconButton>
  );
};

export default StockBell;
