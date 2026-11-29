"use client";

import { useState } from "react";
import type { ProductCardData } from "@/entities/product";
import { AddToCart } from "@/features/add-to-cart";
import { StockBell } from "@/features/notify-on-stock";
import { FavoriteButton } from "@/features/toggle-favorite";
import { formatRub } from "@/shared/lib/money";
import styles from "./style.module.scss";

type PurchaseProps = {
  product: ProductCardData;
};

/** Блок покупки: цена за выбранное количество, кнопка корзины или подписка на поступление, избранное. */
const Purchase = ({ product }: PurchaseProps) => {
  const [quantity, setQuantity] = useState(1);

  const inStock = product.availability === "in_stock";
  const total = formatRub(Number(product.price) * quantity);
  const oldTotal = product.old_price ? formatRub(Number(product.old_price) * quantity) : null;

  return (
    <div className={styles.purchase}>
      <div className={styles.summary}>
        <div className={styles.price}>
          <span className={styles.priceValue}>{total}</span>
          {oldTotal && <span className={styles.oldPrice}>{oldTotal}</span>}
          {product.discount_percent !== null && (
            <span className={styles.discount}>−{product.discount_percent}%</span>
          )}
        </div>

        {quantity > 1 && (
          <p className={styles.unit}>
            {quantity} шт. × {formatRub(product.price)}
          </p>
        )}
      </div>

      <div className={styles.actions}>
        {inStock && (
          <AddToCart
            className={styles.addToCart}
            productId={product.id}
            quantity={quantity}
            onQuantityChange={setQuantity}
          />
        )}
        {!inStock && <StockBell productId={product.id} productName={product.name} />}
        <FavoriteButton product={product} />
      </div>
    </div>
  );
};

export default Purchase;
