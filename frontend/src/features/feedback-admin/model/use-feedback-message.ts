"use client";

import { useEffect, useReducer } from "react";
import { fetchMessage, replyToMessage } from "@/entities/feedback";
import { errorMessage, INVALID_FORM_MESSAGE } from "@/shared/lib/errors";
import { useToast } from "@/shared/ui/toaster";
import { messageReducer } from "./reducers";

const REPLY_MIN_LENGTH = 2;

/** Карточка обращения в админке и отправка ответа на почту. */
export const useFeedbackMessage = (messageId: number) => {
  const toast = useToast();
  const [state, dispatch] = useReducer(messageReducer, {
    message: null,
    failed: false,
    reply: "",
    pending: false,
    showErrors: false,
  });
  const replyError =
    state.showErrors && state.reply.trim().length < REPLY_MIN_LENGTH ? "Напишите текст ответа" : undefined;

  useEffect(() => {
    fetchMessage(messageId)
      .then((message) => dispatch({ type: "load/success", message }))
      .catch(() => dispatch({ type: "load/error" }));
  }, [messageId]);

  const changeReply = (reply: string) => dispatch({ type: "reply/change", reply });

  /** Отправить ответ. Письмо уходит на email отправителя, обращение становится отвеченным. */
  const send = async () => {
    if (state.pending) return;

    const text = state.reply.trim();

    if (text.length < REPLY_MIN_LENGTH) {
      dispatch({ type: "errors/show" });
      toast({ text: INVALID_FORM_MESSAGE, tone: "error" });
      return;
    }

    dispatch({ type: "send/start" });

    try {
      const message = await replyToMessage(messageId, text);
      dispatch({ type: "send/success", message, sentDraft: state.reply });
      toast({ text: "Ответ отправлен на почту" });
    } catch (failure) {
      dispatch({ type: "send/error" });
      toast({ text: errorMessage(failure, "Не удалось отправить ответ"), tone: "error" });
    }
  };

  return { state, replyError, changeReply, send };
};
