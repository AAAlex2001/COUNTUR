"use client";

import { useFavorites } from "@/entities/favorite";
import { CATALOG_PATH, ProductCard, type ProductActions } from "@/entities/product";
import { ACCOUNT_PATH, useUser } from "@/entities/user";
import { LoginPrompt } from "@/features/auth";
import { plural } from "@/shared/lib/text";
import Breadcrumbs from "@/shared/ui/breadcrumbs";
import Button from "@/shared/ui/button";
import EmptyState from "@/shared/ui/empty-state";
import { HeartIcon } from "@/shared/ui/icons";
import Loader from "@/shared/ui/loader";
import styles from "./style.module.scss";

type FavoritesProps = {
  actions: ProductActions;
};

/** Страница избранного: сетка товаров, либо пустой список, либо предложение войти. */
const Favorites = ({ actions }: FavoritesProps) => {
  const { user } = useUser();
  const { products: favorites, loaded, error } = useFavorites();
  const isEmpty = favorites.length === 0;
  const ready = loaded && Boolean(user) && !error;
  const countText = `${favorites.length} ${plural(favorites.length, ["товар", "товара", "товаров"])}`;

  const crumbs = [
    { label: "Главная", href: "/" },
    { label: "Личный кабинет", href: ACCOUNT_PATH },
    { label: "Избранное" },
  ];

  return (
    <section className={styles.favorites}>
      <Breadcrumbs items={crumbs} />

      <div className={styles.header}>
        <div className={styles.titles}>
          <p className={styles.eyebrow}>Ваш список</p>
          <h1 className={styles.title}>Избранное</h1>
        </div>

        {!isEmpty && <p className={styles.count}>{countText}</p>}
      </div>

      {!loaded && <Loader size="lg" />}

      {loaded && error && (
        <p role="alert">Не удалось загрузить избранное. Обновите страницу и попробуйте снова.</p>
      )}

      {loaded && !user && (
        <LoginPrompt
          title="Избранное хранится в аккаунте"
          text="Войдите, чтобы сохранять товары и возвращаться к ним с любого устройства."
        />
      )}

      {ready && isEmpty && (
        <EmptyState
          icon={<HeartIcon />}
          title="В избранном пока пусто"
          text="Нажмите на сердечко на странице товара — он появится здесь."
          action={
            <Button variant="outline" href={CATALOG_PATH}>
              Перейти в каталог
            </Button>
          }
        />
      )}

      {ready && !isEmpty && (
        <ul className={styles.grid}>
          {favorites.map((product) => (
            <li key={product.id}>
              <ProductCard product={product} actions={actions} />
            </li>
          ))}
        </ul>
      )}
    </section>
  );
};

export default Favorites;
