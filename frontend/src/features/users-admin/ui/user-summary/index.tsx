import { customerNumber, type User } from "@/entities/user";
import { formatDate } from "@/shared/lib/date";
import Panel from "@/shared/ui/panel";
import styles from "./style.module.scss";

type UserSummaryProps = {
  user: User;
};

/** Какие уведомления покупатель согласился получать, одной строкой. */
const notifications = (user: User) => {
  const topics: string[] = [];
  if (user.notify_orders) topics.push("о заказах");
  if (user.notify_promo) topics.push("об акциях");

  return topics.length > 0 ? topics.join(", ") : "выключены";
};

/** Профиль покупателя: контакты, адрес, дата регистрации и настройки уведомлений. */
const UserSummary = ({ user }: UserSummaryProps) => {
  const rows = [
    ["ID", `${user.id} · ${customerNumber(user)}`],
    ["Email", user.email],
    ["Телефон", user.phone ?? "—"],
    ["Адрес доставки", user.address ?? "—"],
    ["Регистрация", formatDate(user.created_at)],
    ["Уведомления", notifications(user)],
  ];

  return (
    <Panel title="Профиль">
      <dl className={styles.list}>
        {rows.map(([label, value]) => (
          <div className={styles.row} key={label}>
            <dt className={styles.label}>{label}</dt>
            <dd className={styles.value}>{value}</dd>
          </div>
        ))}
      </dl>
    </Panel>
  );
};

export default UserSummary;
