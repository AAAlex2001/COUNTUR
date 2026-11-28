import type { HeroContent } from "@/entities/landing";

export type HeroTextField = {
  name: keyof Omit<HeroContent, "statistics" | "is_visible">;
  label: string;
  maxLength: number;
  type?: "textarea";
};
