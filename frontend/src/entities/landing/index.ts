export type { Hero, HeroContent, HeroStatistic, Promotion } from "./model/types";
export { getHero } from "./api/hero";
export { getHeroContent } from "./api/hero-content";
export { getPromotion } from "./api/promotion";

export type { PromotionFields } from "./model/types";

export { fetchHero, uploadHeroImage, deleteHeroImage } from "./api/admin-hero";

export { fetchHeroContent, saveHeroContent } from "./api/admin-hero-content";

export { fetchPromotion, savePromotion, uploadPromotionImage } from "./api/admin-promotion";
