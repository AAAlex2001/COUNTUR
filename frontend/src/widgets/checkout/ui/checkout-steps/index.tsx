"use client";

import type { Cart } from "@/entities/cart";
import type { User } from "@/entities/user";
import { ContactsForm, useCheckout } from "@/features/checkout";
import Button from "@/shared/ui/button";
import Steps from "@/shared/ui/steps";
import { CHECKOUT_STEPS } from "../../data";
import OrderSummary from "../order-summary";
import styles from "../../style.module.scss";

type CheckoutStepsProps = {
  user: User;
  cart: Cart;
};

/** Шаги оформления: заголовок текущего шага, его форма и состав заказа. */
const CheckoutSteps = ({ user, cart }: CheckoutStepsProps) => {
  const { state, changeContacts, changeConsent, submitContacts, openStep } = useCheckout(user);

  const stepTitle = CHECKOUT_STEPS[state.step].title;
  const stepLabels = CHECKOUT_STEPS.map((step) => step.label);
  const onContactsStep = state.step === 0;

  return (
    <>
      <div className={styles.header}>
        <div className={styles.titles}>
          <p className={styles.eyebrow}>Оформление заказа</p>
          <h1 className={styles.title}>{stepTitle}</h1>
        </div>

        <p className={styles.counter}>
          Шаг {state.step + 1} из {CHECKOUT_STEPS.length}
        </p>
      </div>

      <Steps steps={stepLabels} current={state.step} />

      <div className={styles.columns}>
        {onContactsStep ? (
          <ContactsForm
            contacts={state.contacts}
            consent={state.consent}
            onChange={changeContacts}
            onConsentChange={changeConsent}
            onSubmit={submitContacts}
          />
        ) : (
          <div className={styles.stub}>
            <p className={styles.stubText}>Этот шаг ещё в разработке.</p>
            <Button variant="outline" onClick={() => openStep(0)}>
              Назад к контактам
            </Button>
          </div>
        )}

        <OrderSummary className={styles.summary} cart={cart} />
      </div>
    </>
  );
};

export default CheckoutSteps;
