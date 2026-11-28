export type {
  AttributeFilter,
  Availability,
  Brand,
  CatalogFilters,
  CatalogView,
  Category,
  CategoryShort,
  Product,
  ProductCardData,
  ProductImage,
  ProductList,
  ProductSort,
  ProductSpec,
  Review,
  ReviewList,
  SitemapEntry,
} from "./model/types";
export {
  getCatalogFilters,
  getCategories,
  getFeaturedProducts,
  getProducts,
  getProductsSitemap,
  type SearchParams,
} from "./api/catalog";
export { REVIEWS_PER_PAGE, getProduct, getProductReviews } from "./api/products";
export { fetchProductReviews } from "./api/reviews";
export { searchProducts } from "./api/search";
export { AVAILABILITY_LABELS } from "./lib/availability";
export { productStructuredData } from "./lib/structured-data";
export { CATALOG_PAGE_SIZE, SORT_OPTIONS, catalogPage, paramValues } from "./lib/catalog";
export { CATALOG_PATH, categoryPath, productPath } from "./lib/paths";
export {
  default as ProductCard,
  type ProductActions,
  type ProductActionsProps,
} from "./ui/product-card";
export { default as Rating, Stars } from "./ui/rating";
export { default as StockStatus } from "./ui/stock-status";

export type {
  PublicationStatus,
  AdminAttribute,
  AdminCategory,
  AttributePayload,
  AdminProduct,
  AdminProductList,
  ProductPayload,
} from "./model/admin-types";

export type { AdminReview, AdminReviewList, ReviewChanges } from "./model/review-types";

export {
  searchAdminProducts,
  fetchAdminProducts,
  fetchAdminProduct,
  fetchAdminCategories,
  createAttribute,
  fetchAdminBrands,
  createProduct,
  updateProduct,
  setProductStatus,
  deleteProduct,
  uploadProductImage,
  deleteProductImage,
  reorderProductImages,
} from "./api/admin";

export { fetchAdminReviews, updateReview, deleteReview } from "./api/admin-reviews";
