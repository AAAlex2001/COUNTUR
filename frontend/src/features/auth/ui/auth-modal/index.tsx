"use client";

import Image from "next/image";
import Link from "next/link";
import type { FormEvent } from "react";
import { useUser } from "@/entities/user";
import { PRIVACY_PATH, TERMS_PATH } from "@/shared/config/site";
import Button from "@/shared/ui/button";
import Checkbox from "@/shared/ui/checkbox";
import CloseButton from "@/shared/ui/close-button";
import Dialog from "@/shared/ui/dialog";
import { ArrowRightIcon } from "@/shared/ui/icons";
import Segmented, { Segment } from "@/shared/ui/segmented";
import type { AuthTab } from "../../model/types";
import { useAuth } from "../../model/use-auth";
import CredentialsFields from "../credentials-fields";
import styles from "./style.module.scss";

type TabTexts = {
  title: string;
  description: string;
  submit: string;
  switchQuestion: string;
  switchLabel: string;
  switchTo: AuthTab;
};

const TEXTS: { login: TabTexts; register: TabTexts } = {
  login: {
    title: "С возвращением",
    description: "Войдите, чтобы увидеть корзину, избранное и заказы.",
    submit: "Войти",
    switchQuestion: "Нет аккаунта?",
    switchLabel: "Регистрация",
    switchTo: "register",
  },
  register: {
    title: "Создайте аккаунт",
    description: "Сохраняйте сборки, отслеживайте заказы и оформляйте покупки быстрее.",
    submit: "Зарегистрироваться",
    switchQuestion: "Уже есть аккаунт?",
    switchLabel: "Вход",
    switchTo: "login",
  },
};

/** Окно входа и регистрации. Открывается из шапки и везде, где нужен аккаунт. */
const AuthModal = () => {
  const { authOpen, closeAuth } = useUser();
  const { state, changeTab, change, togglePassword, submit } = useAuth();
  const { tab, fields } = state;
  const texts = TEXTS[tab];

  /** Отправить форму без перезагрузки страницы. */
  const handleSubmit = (event: FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    submit();
  };

  return (
    <Dialog open={authOpen} onClose={closeAuth} ariaLabel={texts.title} className={styles.window}>
      <div className={styles.head}>
        <span className={styles.logo}>
          <Image src="/logo.svg" alt="" width={30} height={30} unoptimized />
          COUNTUR
        </span>

        <CloseButton onClick={closeAuth} />
      </div>

      <Segmented>
        <Segment active={tab === "login"} onClick={() => changeTab("login")}>Вход</Segment>
        <Segment active={tab === "register"} onClick={() => changeTab("register")}>Регистрация</Segment>
      </Segmented>

      <div className={styles.intro}>
        <h2 className={styles.title}>{texts.title}</h2>
        <p className={styles.description}>{texts.description}</p>
      </div>

      <form className={styles.form} noValidate onSubmit={handleSubmit}>
        <CredentialsFields
          tab={tab}
          fields={fields}
          showPassword={state.showPassword}
          onChange={change}
          onTogglePassword={togglePassword}
        />

        {tab === "register" && (
          <Checkbox size="lg" checked={fields.agree} onChange={(agree) => change({ agree })}>
            Я принимаю{" "}
            <Link className={styles.link} href={TERMS_PATH}>
              условия использования
            </Link>{" "}
            и даю согласие на обработку данных согласно{" "}
            <Link className={styles.link} href={PRIVACY_PATH}>
              политике конфиденциальности
            </Link>
            .
          </Checkbox>
        )}

        <div className={styles.actions}>
          <Button type="submit" loading={state.pending}>
            {texts.submit}
            <ArrowRightIcon className={styles.arrow} />
          </Button>

          <p className={styles.switch}>
            {texts.switchQuestion}
            <Button variant="ghost" size="sm" onClick={() => changeTab(texts.switchTo)}>
              {texts.switchLabel}
            </Button>
          </p>
        </div>
      </form>
    </Dialog>
  );
};

export default AuthModal;
