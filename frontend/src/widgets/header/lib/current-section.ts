import { CATALOG_PATH } from "@/entities/product";

/**
 * Значение aria-current для ссылки шапки: "page" — открыта сама страница,
 * "location" — открыта страница внутри её раздела (карточка товара считается разделом каталога).
 */
export function currentSection(pathname: string, href: string): "page" | "location" | undefined {
  if (pathname === href) return "page";
  if (pathname.startsWith(`${href}/`)) return "location";
  if (href === CATALOG_PATH && pathname.startsWith("/product/")) return "location";

  return undefined;
}
