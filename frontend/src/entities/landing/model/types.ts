/** Картинка первого экрана главной. */
export type Hero = {
  image_url: string | null;
};

/** Показатель первого экрана, например «5 000+ товаров». */
export type HeroStatistic = {
  value: string;
  label: string;
};

/** Тексты, кнопки и показатели первого экрана. */
export type HeroContent = {
  is_visible: boolean;
  overline: string;
  title: string;
  description: string;
  catalog_button_label: string;
  support_button_label: string;
  image_alt: string;
  image_badge: string;
  statistics: HeroStatistic[];
};

/** Рекламный блок главной. */
export type Promotion = {
  label: string;
  title: string;
  text: string;
  button_label: string;
  button_url: string;
  image_url: string | null;
  is_visible: boolean;
};

/** Поля рекламного блока для сохранения, без картинки. */
export type PromotionFields = Omit<Promotion, "image_url">;
