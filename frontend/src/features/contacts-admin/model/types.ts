import type { ContactTextFields, ContactVisibility } from "@/entities/contacts";

type ContactField = {
  name: keyof ContactTextFields;
  label: string;
  maxLength: number;
  type?: "email" | "tel" | "textarea";
  hint?: string;
};

type ContactToggle = {
  name: keyof ContactVisibility;
  label: string;
};

export type ContactsPanel = {
  title: string;
  fields: ContactField[];
  toggles?: ContactToggle[];
};

export type ChangeContact = {
  (name: keyof ContactTextFields, value: string): void;
  (name: keyof ContactVisibility, value: boolean): void;
};
