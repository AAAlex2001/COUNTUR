"use client";

import { formatRub } from "@/shared/lib/money";
import { useUserCart } from "../../model/use-user-cart";
import PagedPanel from "../paged-panel";
import ProductRow from "../product-row";

type UserCartProps = {
  userId: number;
};

/** Корзина покупателя: товары, количество и стоимость строк. */
const UserCart = ({ userId }: UserCartProps) => {
  const { state, items, pages, openPage } = useUserCart(userId);

  return (
    <PagedPanel
      title="Корзина"
      unit={["позиция", "позиции", "позиций"]}
      empty="Корзина пуста."
      state={state}
      pages={pages}
      onPage={openPage}
    >
      {items.map((item) => (
        <ProductRow
          key={item.product.id}
          image={item.product.image_url}
          name={item.product.name}
          slug={item.product.slug}
          meta={`${item.quantity} × ${formatRub(item.product.price)}`}
          price={item.subtotal}
        />
      ))}
    </PagedPanel>
  );
};

export default UserCart;
