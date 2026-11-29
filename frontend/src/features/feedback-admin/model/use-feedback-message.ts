"use client";

import { useEffect, useReducer } from "react";
import { fetchMessage, replyToMessage } from "@/entities/feedback";
import { errorMessage, INVALID_FORM_MESSAGE } from "@/shared/lib/errors";
import { useToast } from "@/shared/ui/toaster";
import { INITIAL_MESSAGE, messageReducer } from "./reducer";

const REPLY_MIN_LENGTH = 2;

/** Карточка обращения в админке и отправка ответа на почту. */
export const useFeedbackMessage = (messageId: number) => {
  const toast = useToast();
  const [state, dispatch] = useReducer(messageReducer, INITIAL_MESSAGE);
  const replyTooShort = state.reply.trim().length < REPLY_MIN_LENGTH;
  const replyError = state.showErrors && replyTooShort ? "Напишите текст ответа" : undefined;

  useEffect(() => {
    let active = true;

    fetchMessage(messageId)
      .then((message) => {
        if (active) dispatch({ type: "load/success", message });
      })
      .catch(() => {
        if (active) dispatch({ type: "load/error" });
      });

    return () => {
      active = false;
    };
  }, [messageId]);

  const changeReply = (reply: string) => dispatch({ type: "reply/change", reply });

  /** Отправить ответ. Письмо уходит на email отправителя, обращение становится отвеченным. */
  const send = async () => {
    if (state.pending) return;

    if (replyTooShort) {
      dispatch({ type: "errors/show" });
      toast({ text: INVALID_FORM_MESSAGE, tone: "error" });
      return;
    }

    dispatch({ type: "send/start" });

    try {
      const message = await replyToMessage(messageId, state.reply.trim());
      dispatch({ type: "send/success", message, sentDraft: state.reply });
      toast({ text: "Ответ отправлен на почту" });
    } catch (failure) {
      dispatch({ type: "send/error" });
      toast({ text: errorMessage(failure, "Не удалось отправить ответ"), tone: "error" });
    }
  };

  return { state, replyError, changeReply, send };
};
