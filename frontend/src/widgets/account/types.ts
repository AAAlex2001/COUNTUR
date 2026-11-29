import type { ComponentType } from "react";
import type { IconProps } from "@/shared/ui/icons/types";

export type AccountSectionId = "profile" | "orders" | "address" | "settings";

export type AccountSectionLink = {
  id: AccountSectionId;
  href: string;
  label: string;
  title: string;
  Icon: ComponentType<IconProps>;
};
