import type { Metadata } from "next";
import { getCollections } from "@/entities/collection";
import { getHero, getHeroContent, getPromotion } from "@/entities/landing";
import { getCategories, getFeaturedProducts } from "@/entities/product";
import Benefits from "@/widgets/benefits";
import Categories from "@/widgets/categories";
import Collections from "@/widgets/collections";
import Hero from "@/widgets/hero";
import Hits from "@/widgets/hits";
import Promotion from "@/widgets/promotion";
import ProductCardActions from "@/widgets/product-card-actions";

export const dynamic = "force-dynamic";

export const metadata: Metadata = {
  alternates: { canonical: "/" },
};

/** Главная страница. Рекламный блок, хиты и подборки показываются, только когда им есть что показать. */
export default async function HomePage() {
  const [hero, heroContent, categories, promotion, featured, collections] = await Promise.all([
    getHero(),
    getHeroContent(),
    getCategories(),
    getPromotion(),
    getFeaturedProducts(),
    getCollections("home"),
  ]);
  const hasHits = featured.products.length > 0;

  return (
    <main>
      <Hero imageUrl={hero.image_url} content={heroContent} />
      <Categories categories={categories} />
      {promotion && <Promotion promotion={promotion} />}
      {hasHits && <Hits products={featured.products} actions={ProductCardActions} />}
      <Collections collections={collections} actions={ProductCardActions} />
      <Benefits />
    </main>
  );
}
