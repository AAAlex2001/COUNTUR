import type { Hero, HeroContent, Promotion, PromotionFields } from "@/entities/landing";

export type HeroTextField = {
  name: keyof Omit<HeroContent, "statistics" | "is_visible">;
  label: string;
  maxLength: number;
  type?: "textarea";
};

export type PromotionTextField = {
  name: keyof Omit<PromotionFields, "is_visible">;
  label: string;
  maxLength: number;
  hint?: string;
  type?: "textarea";
};

type LoadStatus = "loading" | "ready" | "failed";

export type HeroContentState = {
  status: LoadStatus;
  content: HeroContent | null;
  saving: boolean;
};

export type HeroContentAction =
  | { type: "load/start" }
  | { type: "load/success"; content: HeroContent }
  | { type: "load/error" }
  | { type: "fields/change"; changes: Partial<HeroContent> }
  | { type: "save/start" }
  | { type: "save/success"; content: HeroContent }
  | { type: "save/error" };

export type HeroImageState = {
  status: LoadStatus;
  hero: Hero | null;
  pending: boolean;
  confirming: boolean;
};

export type HeroImageAction =
  | { type: "load/start" }
  | { type: "load/success"; hero: Hero }
  | { type: "load/error" }
  | { type: "upload/start" }
  | { type: "upload/success"; hero: Hero }
  | { type: "upload/error" }
  | { type: "remove/ask" }
  | { type: "remove/cancel" }
  | { type: "remove/start" }
  | { type: "remove/success"; hero: Hero }
  | { type: "remove/error" };

export type PromotionState = {
  status: LoadStatus;
  promotion: Promotion | null;
  pending: boolean;
};

export type PromotionAction =
  | { type: "load/start" }
  | { type: "load/success"; promotion: Promotion }
  | { type: "load/error" }
  | { type: "fields/change"; changes: Partial<Promotion> }
  | { type: "save/start" }
  | { type: "save/success"; promotion: Promotion }
  | { type: "save/error" }
  | { type: "upload/start" }
  | { type: "upload/success"; imageUrl: string | null }
  | { type: "upload/error" };
