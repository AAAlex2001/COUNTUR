import { CATALOG_PATH } from "@/entities/product";

/** Текущая страница или раздел, которому принадлежит открытая страница. */
export function currentSection(pathname: string, href: string) {
  if (pathname === href) return "page";
  if (pathname.startsWith(`${href}/`)) return "location";
  if (href === CATALOG_PATH && pathname.startsWith("/product/")) return "location";
}
