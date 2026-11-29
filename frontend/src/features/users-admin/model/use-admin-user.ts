"use client";

import { useEffect, useState } from "react";
import { fetchAdminUser, type User } from "@/entities/user";

/** Загрузить профиль выбранного покупателя. Ответ по прошлому userId не показывается. */
export const useAdminUser = (userId: number) => {
  const [profile, setProfile] = useState<User | null>(null);
  const [failedId, setFailedId] = useState<number | null>(null);

  useEffect(() => {
    const controller = new AbortController();

    fetchAdminUser(userId, controller.signal)
      .then((user) => {
        if (controller.signal.aborted) return;
        setProfile(user);
        setFailedId(null);
      })
      .catch(() => {
        if (controller.signal.aborted) return;
        setProfile(null);
        setFailedId(userId);
      });

    return () => controller.abort();
  }, [userId]);

  return { user: profile?.id === userId ? profile : null, failed: failedId === userId };
};
