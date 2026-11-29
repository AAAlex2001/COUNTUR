import type {
  HeroContentAction,
  HeroContentState,
  HeroImageAction,
  HeroImageState,
  PromotionAction,
  PromotionState,
} from "./types";

export const INITIAL_HERO_CONTENT: HeroContentState = { status: "loading", content: null, saving: false };

export const INITIAL_HERO_IMAGE: HeroImageState = {
  status: "loading",
  hero: null,
  pending: false,
  confirming: false,
};

export const INITIAL_PROMOTION: PromotionState = { status: "loading", promotion: null, pending: false };

/** Обновляет тексты первого экрана и состояние сохранения. */
export const heroContentReducer = (state: HeroContentState, action: HeroContentAction): HeroContentState => {
  switch (action.type) {
    case "load/start":
      return { ...state, status: "loading" };

    case "load/success":
      return { ...state, status: "ready", content: action.content };

    case "load/error":
      return { ...state, status: "failed" };

    case "fields/change":
      return { ...state, content: state.content && { ...state.content, ...action.changes } };

    case "save/start":
      return { ...state, saving: true };

    case "save/success":
      return { ...state, content: action.content, saving: false };

    case "save/error":
      return { ...state, saving: false };

    default:
      return state;
  }
};

/** Обновляет картинку первого экрана, подтверждение удаления и состояние запроса. */
export const heroImageReducer = (state: HeroImageState, action: HeroImageAction): HeroImageState => {
  switch (action.type) {
    case "load/start":
      return { ...state, status: "loading" };

    case "load/success":
      return { ...state, status: "ready", hero: action.hero };

    case "load/error":
      return { ...state, status: "failed" };

    case "upload/start":
    case "remove/start":
      return { ...state, pending: true };

    case "upload/success":
      return { ...state, hero: action.hero, pending: false };

    case "upload/error":
    case "remove/error":
      return { ...state, pending: false };

    case "remove/ask":
      return { ...state, confirming: true };

    case "remove/cancel":
      return { ...state, confirming: false };

    case "remove/success":
      return { ...state, hero: action.hero, pending: false, confirming: false };

    default:
      return state;
  }
};

/** Обновляет рекламный блок, его картинку и состояние запроса. */
export const promotionReducer = (state: PromotionState, action: PromotionAction): PromotionState => {
  switch (action.type) {
    case "load/start":
      return { ...state, status: "loading" };

    case "load/success":
      return { ...state, status: "ready", promotion: action.promotion };

    case "load/error":
      return { ...state, status: "failed" };

    case "fields/change":
      return { ...state, promotion: state.promotion && { ...state.promotion, ...action.changes } };

    case "save/start":
    case "upload/start":
      return { ...state, pending: true };

    case "save/success":
      return { ...state, promotion: action.promotion, pending: false };

    case "upload/success":
      return {
        ...state,
        promotion: state.promotion && { ...state.promotion, image_url: action.imageUrl },
        pending: false,
      };

    case "save/error":
    case "upload/error":
      return { ...state, pending: false };

    default:
      return state;
  }
};
