/** Наличие товара. */
export type Availability = "in_stock" | "out_of_stock" | "expected";

/** Сортировка каталога. */
export type ProductSort = "popular" | "price_asc" | "price_desc" | "name_asc" | "name_desc";

/** Вид каталога: плиткой или списком. */
export type CatalogView = "grid" | "list";

/** Производитель. */
export type Brand = {
  id: number;
  slug: string;
  name: string;
};

/** Категория внутри карточки товара. */
export type CategoryShort = {
  id: number;
  slug: string;
  name: string;
};

/** Категория с количеством опубликованных товаров. */
export type Category = CategoryShort & {
  products_count: number;
};

/** Фото товара. */
export type ProductImage = {
  id: number;
  url: string;
  sort_order: number;
};

/** Характеристика товара. */
export type ProductSpec = {
  attribute_id: number;
  group: string;
  name: string;
  value: string;
};

/** Товар в списке: каталог, подборки, избранное. */
export type ProductCardData = {
  id: number;
  slug: string;
  name: string;
  category: CategoryShort;
  brand: Brand | null;
  highlights: string[];
  price: string;
  old_price: string | null;
  discount_percent: number | null;
  availability: Availability;
  is_hit: boolean;
  image_url: string | null;
  rating: string | null;
  reviews_count: number;
};

/** Товар целиком для страницы товара. */
export type Product = ProductCardData & {
  sku: string | null;
  short_description: string | null;
  description: string | null;
  images: ProductImage[];
  specs: ProductSpec[];
};

/** Страница списка товаров. */
export type ProductList = {
  products: ProductCardData[];
  total: number;
};

/** Адрес товара и дата изменения для карты сайта. */
export type SitemapEntry = {
  slug: string;
  updated_at: string;
};

/** Отзыв о товаре. */
export type Review = {
  id: number;
  author_name: string;
  rating: number;
  text: string;
  created_at: string;
};

/** Страница отзывов товара. */
export type ReviewList = {
  reviews: Review[];
  total: number;
};

/** Фильтр каталога по характеристике. */
export type AttributeFilter = {
  id: number;
  group: string;
  name: string;
  values: string[];
};

/** Данные панели фильтров каталога. */
export type CatalogFilters = {
  price_min: string | null;
  price_max: string | null;
  brands: Brand[];
  attributes: AttributeFilter[];
};
