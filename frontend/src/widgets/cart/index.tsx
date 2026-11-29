"use client";

import { useCart } from "@/entities/cart";
import { CATALOG_PATH } from "@/entities/product";
import { ACCOUNT_PATH, useUser } from "@/entities/user";
import { LoginPrompt } from "@/features/auth";
import { CartItemRow } from "@/features/cart-item";
import { plural } from "@/shared/lib/text";
import Breadcrumbs from "@/shared/ui/breadcrumbs";
import Button from "@/shared/ui/button";
import EmptyState from "@/shared/ui/empty-state";
import { CartIcon } from "@/shared/ui/icons";
import Loader from "@/shared/ui/loader";
import Summary from "./ui/summary";
import styles from "./style.module.scss";

/** Страница корзины: список товаров и блок «Итого», либо пустая корзина, либо предложение войти. */
const Cart = () => {
  const { user } = useUser();
  const { cart, loaded, error } = useCart();
  const positions = cart.items.length;
  const isEmpty = positions === 0;
  const ready = loaded && Boolean(user) && !error;
  const positionsText = `${positions} ${plural(positions, ["позиция", "позиции", "позиций"])}`;
  const quantityText = `${cart.total_quantity} ${plural(cart.total_quantity, ["товар", "товара", "товаров"])}`;

  const crumbs = [
    { label: "Главная", href: "/" },
    { label: "Личный кабинет", href: ACCOUNT_PATH },
    { label: "Корзина" },
  ];

  return (
    <section className={styles.cart}>
      <Breadcrumbs items={crumbs} />

      <div className={styles.header}>
        <div className={styles.titles}>
          <p className={styles.eyebrow}>Ваш заказ</p>
          <h1 className={styles.title}>Корзина</h1>
        </div>

        {!isEmpty && (
          <p className={styles.counts}>
            {positionsText} · {quantityText}
          </p>
        )}
      </div>

      {!loaded && <Loader size="lg" />}

      {loaded && error && (
        <p role="alert">Не удалось загрузить корзину. Обновите страницу и попробуйте снова.</p>
      )}

      {loaded && !user && (
        <LoginPrompt
          title="Корзина хранится в аккаунте"
          text="Войдите, чтобы добавлять товары и оформлять заказы."
        />
      )}

      {ready && isEmpty && (
        <EmptyState
          icon={<CartIcon />}
          title="В корзине пока пусто"
          text="Добавьте комплектующие из каталога — поможем проверить совместимость."
          action={
            <Button variant="outline" href={CATALOG_PATH}>
              Перейти в каталог
            </Button>
          }
        />
      )}

      {ready && !isEmpty && (
        <div className={styles.columns}>
          <ul className={styles.items}>
            {cart.items.map((item) => (
              <li key={item.product.id}>
                <CartItemRow item={item} />
              </li>
            ))}
          </ul>

          <Summary className={styles.summary} cart={cart} />
        </div>
      )}
    </section>
  );
};

export default Cart;
