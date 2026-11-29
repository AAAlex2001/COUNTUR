"use client";

import { useCart } from "@/entities/cart";
import { CATALOG_PATH } from "@/entities/product";
import { useUser } from "@/entities/user";
import { LoginPrompt } from "@/features/auth";
import Button from "@/shared/ui/button";
import EmptyState from "@/shared/ui/empty-state";
import { CartIcon } from "@/shared/ui/icons";
import Loader from "@/shared/ui/loader";
import CheckoutSteps from "./ui/checkout-steps";
import styles from "./style.module.scss";

/** Оформление заказа: доступно после входа и только с непустой корзиной. */
const Checkout = () => {
  const { user } = useUser();
  const { cart, loaded, error } = useCart();
  const hasItems = cart.items.length > 0;

  if (!loaded) {
    return <Loader size="lg" />;
  }

  if (error) {
    return (
      <section className={styles.checkout}>
        <p role="alert">Не удалось загрузить корзину. Обновите страницу и попробуйте снова.</p>
      </section>
    );
  }

  if (!user) {
    return (
      <section className={styles.checkout}>
        <LoginPrompt
          title="Войдите, чтобы оформить заказ"
          text="Заказ привяжется к аккаунту — так его проще отследить."
        />
      </section>
    );
  }

  return (
    <section className={styles.checkout}>
      {!hasItems && (
        <EmptyState
          icon={<CartIcon />}
          title="Оформлять пока нечего"
          text="Добавьте товары в корзину — и возвращайтесь к оформлению."
          action={
            <Button variant="outline" href={CATALOG_PATH}>
              Перейти в каталог
            </Button>
          }
        />
      )}

      {hasItems && <CheckoutSteps key={user.id} user={user} cart={cart} />}
    </section>
  );
};

export default Checkout;
