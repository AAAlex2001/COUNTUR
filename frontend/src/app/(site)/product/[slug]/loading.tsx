import { ProductLoading } from "@/widgets/product-details";

/** Показывается, пока сервер собирает страницу товара. */
export default function Loading() {
  return (
    <main>
      <ProductLoading />
    </main>
  );
}
