import Button from "@/shared/ui/button";
import { ArrowRightIcon } from "@/shared/ui/icons";
import styles from "./style.module.scss";

type SectionHeadingProps = {
  eyebrow?: string;
  as?: "h1" | "h2";
  title: string;
  actionLabel?: string;
  actionHref?: string;
};

/** Заголовок раздела: надзаголовок, заголовок и необязательная ссылка-кнопка справа. */
const SectionHeading = ({ as: Heading = "h2", eyebrow, title, actionLabel, actionHref }: SectionHeadingProps) => {
  const hasAction = actionLabel && actionHref;

  return (
    <div className={styles.heading}>
      <div className={styles.titles}>
        {eyebrow && <p className={styles.eyebrow}>{eyebrow}</p>}
        <Heading className={styles.title}>{title}</Heading>
      </div>

      {hasAction && (
        <Button variant="ghost" href={actionHref}>
          {actionLabel}
          <ArrowRightIcon />
        </Button>
      )}
    </div>
  );
};

export default SectionHeading;
