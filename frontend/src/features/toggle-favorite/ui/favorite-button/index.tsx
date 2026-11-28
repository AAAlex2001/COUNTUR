"use client";

import type { ProductCardData } from "@/entities/product";
import IconButton from "@/shared/ui/icon-button";
import { HeartIcon } from "@/shared/ui/icons";
import { useToggleFavorite } from "../../model/use-toggle-favorite";

type FavoriteButtonProps = {
  product: ProductCardData;
  size?: "lg" | "md";
  className?: string;
};

/** Кнопка-сердечко: добавляет товар в избранное или убирает из него. */
const FavoriteButton = ({ product, size = "lg", className }: FavoriteButtonProps) => {
  const { pending, active, toggle } = useToggleFavorite(product);

  return (
    <IconButton
      className={className}
      tone="outline"
      size={size}
      pressed={active}
      ariaLabel={active ? "Убрать из избранного" : "Добавить в избранное"}
      loading={pending}
      onClick={toggle}
    >
      <HeartIcon />
    </IconButton>
  );
};

export default FavoriteButton;
