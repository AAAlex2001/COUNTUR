import type { Requisite } from "@/shared/ui/requisites-card";
import type { ContactsSettings } from "../model/types";

/** Собирает ссылку для звонка из отформатированного номера. */
export const phoneHref = (phone: string) => `tel:${phone.replace(/[^\d+]/g, "")}`;

/** Собирает заполненные реквизиты оператора. Пустые телефон и почту берёт из контактов магазина. */
export const getOperatorRequisites = (contacts: ContactsSettings): Requisite[] => {
  const phone = contacts.operator_phone || contacts.phone;
  const email = contacts.operator_email || contacts.email;
  const registrationNumbers = [contacts.inn, contacts.ogrn].filter((number) => number !== "").join(" / ");

  const requisites: Requisite[] = [
    { label: "Наименование", value: contacts.operator_name },
    { label: "ИНН / ОГРН", value: registrationNumbers },
    { label: "Юридический адрес", value: contacts.legal_address },
    { label: "Электронная почта", value: email, href: `mailto:${email}` },
    { label: "Телефон", value: phone, href: phoneHref(phone) },
    { label: "Канал для юридических обращений", value: contacts.legal_contact },
  ];

  return requisites.filter((requisite) => requisite.value !== "");
};
