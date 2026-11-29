import { getOperatorRequisites, type ContactsSettings } from "@/entities/contacts";
import type { LegalDocument } from "@/entities/document";
import { CONTACTS_PATH, DOCUMENTS_PATH } from "@/shared/config/site";
import { formatShortDate } from "@/shared/lib/date";
import Breadcrumbs from "@/shared/ui/breadcrumbs";
import Button from "@/shared/ui/button";
import { ArrowRightIcon } from "@/shared/ui/icons";
import RequisitesCard from "@/shared/ui/requisites-card";
import RichContent from "@/shared/ui/rich-content";
import { withHeadings } from "./lib/headings";
import Toc from "./ui/toc";
import styles from "./style.module.scss";

type LegalDocumentPageProps = {
  document: LegalDocument;
  contacts: ContactsSettings | null;
};

/** Показать документ магазина. Боковая колонка с оглавлением есть только у документов с разделами. */
const LegalDocumentPage = ({ document, contacts }: LegalDocumentPageProps) => {
  const { content, headings } = withHeadings(document.content);
  const requisites = contacts ? getOperatorRequisites(contacts) : [];
  const hasSections = headings.length > 0;
  const showRequisites = requisites.length > 0 || Boolean(contacts?.operator_note);

  const crumbs = [
    { label: "Главная", href: "/" },
    { label: "Документы", href: DOCUMENTS_PATH },
    { label: document.title },
  ];

  return (
    <main className={styles.page}>
      <div className={styles.intro}>
        <Breadcrumbs items={crumbs} />

        <div className={styles.heading}>
          <p className={styles.eyebrow}>Документы магазина</p>
          <h1 className={styles.title}>{document.title}</h1>
          {document.description && <p className={styles.description}>{document.description}</p>}
        </div>

        <p className={styles.revision}>
          Дата редакции
          <span className={styles.date}>{formatShortDate(document.updated_at)}</span>
        </p>
      </div>

      <hr className={styles.divider} />

      <div className={styles.columns}>
        {hasSections && (
          <aside className={styles.sidebar}>
            <Toc headings={headings} />

            <div className={styles.help}>
              <p className={styles.helpTitle}>Есть вопрос?</p>
              <p className={styles.helpText}>Уточните информацию у поддержки магазина.</p>
              {contacts?.email && (
                <a className={styles.helpEmail} href={`mailto:${contacts.email}`}>{contacts.email}</a>
              )}
              <Button variant="ghost" size="sm" href={CONTACTS_PATH}>
                Контакты
                <ArrowRightIcon />
              </Button>
            </div>
          </aside>
        )}

        <article className={styles.document} id="top">
          <RichContent html={content} />

          {contacts && showRequisites && (
            <RequisitesCard
              title={contacts.operator_title}
              items={requisites}
              note={contacts.operator_note}
            />
          )}

          <div className={styles.end}>
            <Button variant="ghost" size="sm" href="#top">
              К началу документа
              <ArrowRightIcon className={styles.upIcon} />
            </Button>
          </div>
        </article>
      </div>
    </main>
  );
};

export default LegalDocumentPage;
