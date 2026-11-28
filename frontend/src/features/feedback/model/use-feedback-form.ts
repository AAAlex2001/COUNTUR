"use client";

import { useReducer } from "react";
import { sendFeedback, type FeedbackFields } from "@/entities/feedback";
import { errorMessage } from "@/shared/lib/errors";
import { useToast } from "@/shared/ui/toaster";
import { EMPTY_FIELDS, feedbackReducer } from "./reducer";
import { validateFeedback } from "./validate";

/** Форма обратной связи: поля, согласие и отправка. */
export const useFeedbackForm = () => {
  const toast = useToast();
  const [state, dispatch] = useReducer(feedbackReducer, {
    fields: EMPTY_FIELDS,
    pending: false,
    sent: false,
  });
  const { fields } = state;

  const change = (changes: Partial<FeedbackFields>) =>
    dispatch({ type: "fields/change", changes });

  const reset = () => dispatch({ type: "reset" });

  const send = async () => {
    const error = validateFeedback(fields);

    if (error) {
      toast({ text: error, tone: "error" });

      return;
    }

    dispatch({ type: "send/start" });

    try {
      await sendFeedback(fields);
      dispatch({ type: "send/success" });
      toast({ text: "Сообщение отправлено" });
    } catch (failure) {
      dispatch({ type: "send/error" });
      toast({ text: errorMessage(failure, "Не удалось отправить сообщение"), tone: "error" });
    }
  };

  return { state, change, send, reset };
};
