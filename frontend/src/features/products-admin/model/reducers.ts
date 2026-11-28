import type {
  AttributeAction,
  AttributeState,
  EditorAction,
  EditorState,
  FormAction,
  FormState,
  ListAction,
  ListState,
} from "./types";

/** Обновляет запрос поиска, страницу и список товаров. */
export const listReducer = (state: ListState, action: ListAction): ListState => {
  switch (action.type) {
    case "search/change":
      return { ...state, search: action.value };

    case "load/start":
      return { ...state, query: action.query, page: action.page, loading: true, failed: false };

    case "load/success":
      return { ...state, list: action.list, loading: false };

    case "load/error":
      return { ...state, loading: false, failed: true };

    default:
      return state;
  }
};

/** Обновляет редактируемый товар и его категорию. */
export const editorReducer = (state: EditorState, action: EditorAction): EditorState => {
  switch (action.type) {
    case "load/success":
      return {
        status: "ready",
        categories: action.categories,
        brands: action.brands,
        product: action.product,
      };

    case "load/error":
      return { ...state, status: "failed" };

    case "product/change": {
      const { brand } = action.product;
      const known = !brand || state.brands.some((item) => item.id === brand.id);

      return {
        ...state,
        product: action.product,
        brands: known ? state.brands : [...state.brands, brand],
      };
    }

    case "category/change":
      return {
        ...state,
        categories: state.categories.map((category) =>
          category.id === action.category.id ? action.category : category,
        ),
      };

    default:
      return state;
  }
};

/** Обновляет форму характеристики товара. */
export const attributeReducer = (state: AttributeState, action: AttributeAction): AttributeState => {
  switch (action.type) {
    case "fields/change":
      return { ...state, fields: { ...state.fields, ...action.changes } };

    case "save/start":
      return { ...state, pending: true };

    case "errors/show":
      return { ...state, showErrors: true };

    case "save/success":
      return { fields: { ...state.fields, name: "" }, pending: false, showErrors: false };

    case "save/error":
      return { ...state, pending: false };

    default:
      return state;
  }
};

/** Обновляет поля товара и состояние сохранения. */
export const formReducer = (state: FormState, action: FormAction): FormState => {
  switch (action.type) {
    case "product/created":
      return { ...state, createdId: action.id };

    case "fields/change":
      return { ...state, fields: { ...state.fields, ...action.changes } };

    case "errors/show":
      return { ...state, showErrors: true };

    case "save/start":
      return { ...state, pending: true };

    case "save/finish":
      return { ...state, pending: false };

    default:
      return state;
  }
};
