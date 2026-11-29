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

export const INITIAL_LIST: ListState = {
  search: "",
  query: "",
  page: 1,
  list: null,
  loading: true,
  failed: false,
};

export const INITIAL_EDITOR: EditorState = {
  status: "loading",
  categories: [],
  brands: [],
  product: null,
};

export const INITIAL_ATTRIBUTE: AttributeState = {
  fields: { group: "Общие", name: "" },
  pending: false,
  showErrors: false,
};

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

/** Обновляет редактируемый товар, категории и бренды. */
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

    case "product/change":
      return { ...state, product: action.product };

    case "brand/add":
      return { ...state, brands: [...state.brands, action.brand] };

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

/** Обновляет форму нового параметра категории. */
export const attributeReducer = (state: AttributeState, action: AttributeAction): AttributeState => {
  switch (action.type) {
    case "fields/change":
      return { ...state, fields: { ...state.fields, ...action.changes } };

    case "errors/show":
      return { ...state, showErrors: true };

    case "save/start":
      return { ...state, pending: true };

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
    case "fields/change":
      return { ...state, fields: { ...state.fields, ...action.changes } };

    case "errors/show":
      return { ...state, showErrors: true };

    case "save/start":
      return { ...state, pending: true };

    case "save/success":
      return { ...state, pending: false };

    case "save/error":
      return { ...state, pending: false };

    case "create/success":
      return { ...state, createdId: action.id };

    default:
      return state;
  }
};
