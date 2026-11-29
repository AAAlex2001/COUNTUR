"use client";

import { useRef, type ChangeEvent, type ReactNode } from "react";
import Button from "@/shared/ui/button";

type FileButtonProps = {
  children: ReactNode;
  onSelect: (files: File[]) => void;
  accept?: string;
  multiple?: boolean;
  loading?: boolean;
};

/** Кнопка, которая открывает выбор файлов и отдаёт выбранные в onSelect. */
const FileButton = ({ children, onSelect, accept, multiple, loading }: FileButtonProps) => {
  const input = useRef<HTMLInputElement>(null);

  /** Отдать выбранные файлы и очистить поле, чтобы тот же файл можно было выбрать снова. */
  const selectFiles = (event: ChangeEvent<HTMLInputElement>) => {
    onSelect(Array.from(event.target.files ?? []));
    event.target.value = "";
  };

  return (
    <>
      <Button variant="outline" loading={loading} onClick={() => input.current?.click()}>
        {children}
      </Button>

      <input
        ref={input}
        type="file"
        hidden
        accept={accept}
        multiple={multiple}
        onChange={selectFiles}
      />
    </>
  );
};

export default FileButton;
