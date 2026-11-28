"use client";

import { SearchIcon } from "@/shared/ui/icons";
import Input from "@/shared/ui/input";
import { useCatalogSearch } from "../../model/use-catalog-search";
import styles from "./style.module.scss";

type SearchFilterProps = {
  className?: string;
};

/** Поиск по каталогу от двух символов: запрос уходит в адрес через паузу после ввода или сразу по Enter. */
const SearchFilter = ({ className }: SearchFilterProps) => {
  const { value, change, apply } = useCatalogSearch();

  return (
    <form
      className={className}
      role="search"
      onSubmit={(event) => {
        event.preventDefault();
        apply();
      }}
    >
      <Input
        className={styles.field}
        type="search"
        placeholder="Поиск по каталогу…"
        ariaLabel="Поиск по каталогу"
        maxLength={100}
        autoComplete="off"
        icon={<SearchIcon />}
        value={value}
        onChange={change}
      />
    </form>
  );
};

export default SearchFilter;
