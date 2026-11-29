import type { ReactNode } from "react";
import { plural } from "@/shared/lib/text";
import Button from "@/shared/ui/button";
import LoadingArea from "@/shared/ui/loading-area";
import Pagination from "@/shared/ui/pagination";
import Panel from "@/shared/ui/panel";
import type { PageState } from "../../model/types";
import styles from "./style.module.scss";

type PagedPanelProps = {
  title: string;
  unit: [string, string, string];
  empty: string;
  state: PageState;
  pages: number;
  onPage: (page: number) => void;
  children: ReactNode;
};

/** Панель со списком покупателя: счётчик в заголовке, пустое состояние, лоадер, повтор загрузки и листание. Дети — строки `<li>`. */
const PagedPanel = ({ title, unit, empty, state, pages, onPage, children }: PagedPanelProps) => {
  const loaded = !state.loading && !state.failed;
  const isEmpty = loaded && state.total === 0;
  const hasItems = loaded && state.total > 0;
  const retry = () => onPage(state.page);

  const counter = state.total > 0 && (
    <span className={styles.total}>
      {state.total} {plural(state.total, unit)}
    </span>
  );

  return (
    <Panel title={title} action={counter}>
      {state.failed && (
        <p className={styles.error}>
          Не удалось загрузить данные.{" "}
          <Button variant="ghost" size="sm" onClick={retry}>
            Повторить
          </Button>
        </p>
      )}

      {isEmpty && <p className={styles.empty}>{empty}</p>}

      <LoadingArea className={styles.body} loading={state.loading}>
        {hasItems && <ul className={styles.list}>{children}</ul>}

        <Pagination page={state.page} pages={pages} disabled={state.loading} onChange={onPage} />
      </LoadingArea>
    </Panel>
  );
};

export default PagedPanel;
