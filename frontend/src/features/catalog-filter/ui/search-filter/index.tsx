"use client";

import type { FormEvent } from "react";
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

  /** Применить поиск по Enter без перезагрузки страницы. */
  const handleSubmit = (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    apply();
  };

  return (
    <form className={className} role="search" onSubmit={handleSubmit}>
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
