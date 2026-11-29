/** Похоже ли значение на email: что-то@что-то.что-то. */
export const isEmail = (value: string): boolean => /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(value.trim());
