import type { ContactsSettings, ContactTextFields, ContactVisibility } from "@/entities/contacts";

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

export type ContactsState = {
  status: "loading" | "ready" | "failed";
  settings: ContactsSettings | null;
  saving: boolean;
};

export type ContactsAction =
  | { type: "load/start" }
  | { type: "load/success"; settings: ContactsSettings }
  | { type: "load/error" }
  | { type: "fields/change"; changes: Partial<ContactsSettings> }
  | { type: "save/start" }
  | { type: "save/success"; settings: ContactsSettings }
  | { type: "save/error" };
