import type { ReactNode } from "react";
import { plural } from "@/shared/lib/text";
import LoadingArea from "@/shared/ui/loading-area";
import Pagination from "@/shared/ui/pagination";
import Panel from "@/shared/ui/panel";
import type { PageStatus } from "../../model/types";
import styles from "./style.module.scss";

type PagedPanelProps = {
  title: string;
  unit: [string, string, string];
  empty: string;
  state: PageStatus;
  pages: number;
  onPage: (page: number) => void;
  children: ReactNode;
};

/** Панель со списком покупателя: счётчик в заголовке, пустое состояние, лоадер и листание. Дети — строки `<li>`. */
const PagedPanel = ({ title, unit, empty, state, pages, onPage, children }: PagedPanelProps) => (
  <Panel
    title={title}
    action={
      state.total > 0 && (
        <span className={styles.total}>
          {state.total} {plural(state.total, unit)}
        </span>
      )
    }
  >
    {state.failed && <p className={styles.error}>Не удалось загрузить данные.</p>}

    {!state.loading && !state.failed && state.total === 0 && (
      <p className={styles.empty}>{empty}</p>
    )}

    <LoadingArea className={styles.body} loading={state.loading}>
      {state.total > 0 && !state.loading && !state.failed && <ul className={styles.list}>{children}</ul>}

      <Pagination page={state.page} pages={pages} disabled={state.loading} onChange={onPage} />
    </LoadingArea>
  </Panel>
);

export default PagedPanel;
