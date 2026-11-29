import { absoluteUrl } from "@/shared/config/site";
import type { Product } from "../model/types";
import { productPath } from "./paths";

/** Наличие товара в терминах schema.org. */
const OFFER_AVAILABILITY = {
  in_stock: "https://schema.org/InStock",
  expected: "https://schema.org/PreOrder",
  out_of_stock: "https://schema.org/OutOfStock",
};

/** Указать оценку товара, если у него есть отзывы. */
function productRating(product: Product) {
  if (!product.rating || product.reviews_count === 0) return undefined;

  return {
    "@type": "AggregateRating",
    ratingValue: product.rating,
    reviewCount: product.reviews_count,
  };
}

/** Описать товар и предложение магазина для поисковых систем. */
export function productStructuredData(product: Product) {
  return {
    "@context": "https://schema.org",
    "@type": "Product",
    name: product.name,
    sku: product.sku ?? undefined,
    description: product.short_description ?? undefined,
    image: product.images.map((image) => absoluteUrl(image.url)),
    brand: product.brand ? { "@type": "Brand", name: product.brand.name } : undefined,
    category: product.category.name,
    aggregateRating: productRating(product),
    offers: {
      "@type": "Offer",
      url: absoluteUrl(productPath(product.slug)),
      price: product.price,
      priceCurrency: "RUB",
      availability: OFFER_AVAILABILITY[product.availability],
    },
  };
}
