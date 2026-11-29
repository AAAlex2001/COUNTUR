/** Минимальная длина пароля покупателя. Такое же правило проверяет бэкенд. */
const PASSWORD_MIN_LENGTH = 8;

/** Текст ошибки, если новый пароль не подходит, или null. */
export const passwordError = (password: string): string | null => {
  if (password.length < PASSWORD_MIN_LENGTH) return `Пароль короче ${PASSWORD_MIN_LENGTH} символов`;
  if (!/[a-zа-яё]/i.test(password) || !/\d/.test(password)) return "В пароле должны быть и буквы, и цифры";

  return null;
};
