import type {
  EditorAction,
  EditorState,
  FormAction,
  FormState,
  ListAction,
  ListState,
  PickerAction,
  PickerState,
} from "./types";

/** Обновляет список подборок. */
export const listReducer = (state: ListState, action: ListAction): ListState => {
  switch (action.type) {
    case "load/success":
      return { collections: action.collections, failed: false };

    case "load/error":
      return { ...state, failed: true };

    default:
      return state;
  }
};

/** Загружает подборку для редактирования и применяет изменения. */
export const editorReducer = (state: EditorState, action: EditorAction): EditorState => {
  switch (action.type) {
    case "load/success":
      return { status: "ready", collection: action.collection };

    case "load/error":
      return { ...state, status: "failed" };

    case "collection/change":
      return { ...state, collection: action.collection };

    default:
      return state;
  }
};

/** Обновляет поля формы подборки и состояние сохранения. */
export const formReducer = (state: FormState, action: FormAction): FormState => {
  switch (action.type) {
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

/** Обновляет поиск товаров для подборки. */
export const pickerReducer = (state: PickerState, action: PickerAction): PickerState => {
  switch (action.type) {
    case "query/change":
      if (action.query.trim() === state.query.trim()) return { ...state, query: action.query };
      return { query: action.query, results: [], loading: Boolean(action.query.trim()), failed: false };

    case "results/finish":
      return { ...state, results: action.results, loading: false, failed: false };

    case "results/error":
      return { ...state, loading: false, failed: true };

    case "results/retry":
      return { ...state, loading: true, failed: false };

    case "clear":
      return { query: "", results: [], loading: false, failed: false };

    default:
      return state;
  }
};
