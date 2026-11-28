"use client";

import { useEffect, useRef, useState } from "react";

/** Отметить товары, для которых запрос уже отправлен. */
export function usePendingItems(session: AbortSignal) {
  const pending = useRef(new Set<number>());
  const [savingIds, setSavingIds] = useState<number[]>([]);

  useEffect(() => {
    function clear() {
      pending.current.clear();
      setSavingIds([]);
    }

    session.addEventListener("abort", clear);
    return () => session.removeEventListener("abort", clear);
  }, [session]);

  function start(id: number) {
    if (pending.current.has(id)) return false;
    pending.current.add(id);
    setSavingIds([...pending.current]);
    return true;
  }

  function finish(id: number) {
    if (session.aborted) return;
    pending.current.delete(id);
    setSavingIds([...pending.current]);
  }

  return { savingIds, start, finish };
}
