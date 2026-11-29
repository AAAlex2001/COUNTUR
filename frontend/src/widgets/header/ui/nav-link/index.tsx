"use client";

import cn from "classnames";
import Link from "next/link";
import { usePathname } from "next/navigation";
import type { ReactNode } from "react";
import { currentSection } from "../../lib/current-section";
import styles from "./style.module.scss";

type NavLinkProps = {
  href: string;
  children: ReactNode;
  className?: string;
  ariaLabel?: string;
};

/** Ссылка шапки; подсвечена, когда открыта её страница или раздел. */
const NavLink = ({ href, children, className, ariaLabel }: NavLinkProps) => {
  const pathname = usePathname();

  return (
    <Link
      className={cn(styles.link, className)}
      href={href}
      aria-current={currentSection(pathname, href)}
      aria-label={ariaLabel}
    >
      {children}
    </Link>
  );
};

export default NavLink;
