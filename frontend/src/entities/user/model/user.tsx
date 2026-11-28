"use client";

import { createContext, useContext, useState, type ReactNode } from "react";
import { updateProfile } from "../api/auth";
import type { User, UserChanges } from "./types";

type UserValue = {
  user: User | null;
  sessionSignal: AbortSignal;
  setUser: (user: User | null) => void;
  saveProfile: (changes: UserChanges) => Promise<User>;
  authOpen: boolean;
  openAuth: () => void;
  closeAuth: () => void;
};

const UserContext = createContext<UserValue | null>(null);

type UserProviderProps = {
  initialUser: User | null;
  children: ReactNode;
};

/** Хранит текущего покупателя и состояние окна входа. Покупатель известен с сервера сразу. */
export const UserProvider = ({ initialUser, children }: UserProviderProps) => {
  const [user, setCurrentUser] = useState(initialUser);
  const [session, setSession] = useState(() => new AbortController());
  const [authOpen, setAuthOpen] = useState(false);

  /** Завершить запросы прежнего покупателя при входе или выходе. */
  function setUser(next: User | null) {
    if (session.signal.aborted) return;

    if (next?.id !== user?.id) {
      session.abort();
      setSession(new AbortController());
    }
    setCurrentUser(next);
  }

  /** Применить сохранённые поля к действующему профилю. */
  async function saveProfile(changes: UserChanges) {
    const updated = await updateProfile(changes);
    if (session.signal.aborted) return updated;

    const fields = Object.keys(changes) as (keyof UserChanges)[];
    const saved = Object.fromEntries(fields.map((key) => [key, updated[key]]));

    setCurrentUser((current) => current?.id === updated.id ? { ...current, ...saved } : current);
    return updated;
  }

  const value = {
    user,
    sessionSignal: session.signal,
    setUser,
    saveProfile,
    authOpen,
    openAuth: () => setAuthOpen(true),
    closeAuth: () => setAuthOpen(false),
  };

  return <UserContext.Provider value={value}>{children}</UserContext.Provider>;
};

/** Покупатель из UserProvider и управление окном входа. */
export const useUser = (): UserValue => {
  const value = useContext(UserContext);

  if (!value) {
    throw new Error("useUser можно вызывать только внутри UserProvider");
  }

  return value;
};
