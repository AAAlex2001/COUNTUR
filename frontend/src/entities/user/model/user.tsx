"use client";

import { createContext, useContext, useState, type ReactNode } from "react";
import { updateProfile } from "../api/auth";
import type { User, UserChanges } from "./types";

/** Покупатель, сессия его запросов и окно входа. */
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

  /** Запомнить покупателя после входа или выхода. При смене аккаунта отменить запросы прежнего. */
  function setUser(next: User | null) {
    if (session.signal.aborted) return;

    const accountChanged = next?.id !== user?.id;
    if (accountChanged) {
      session.abort();
      setSession(new AbortController());
    }

    setCurrentUser(next);
  }

  /**
   * Сохранить поля профиля и обновить в состоянии только их:
   * ответ на соседнее сохранение не затрёт свежие значения других полей.
   */
  async function saveProfile(changes: UserChanges) {
    const updated = await updateProfile(changes);
    if (session.signal.aborted) return updated;

    const fields = Object.keys(changes) as (keyof UserChanges)[];
    const saved = Object.fromEntries(fields.map((field) => [field, updated[field]]));

    setCurrentUser((current) => (current?.id === updated.id ? { ...current, ...saved } : current));
    return updated;
  }

  const value: UserValue = {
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
