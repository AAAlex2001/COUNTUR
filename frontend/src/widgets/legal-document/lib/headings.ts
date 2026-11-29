/** Раздел документа в оглавлении. */
export type Heading = {
  id: string;
  title: string;
};

/** Заголовок раздела в HTML документа. Бэкенд после очистки сохраняет их как `<h2>` без атрибутов. */
const SECTION_HEADING = /<h2>(.*?)<\/h2>/g;

/** Текст заголовка для оглавления: без тегов и с обычными символами вместо HTML-сущностей. */
const headingText = (html: string): string =>
  html
    .replace(/<[^>]+>/g, "")
    .replaceAll("&nbsp;", " ")
    .replaceAll("&quot;", '"')
    .replaceAll("&#39;", "'")
    .replaceAll("&lt;", "<")
    .replaceAll("&gt;", ">")
    .replaceAll("&amp;", "&"); // последним, чтобы «&amp;lt;» осталось текстом «&lt;»

/** Проставить заголовкам разделов якоря section-1, section-2… и собрать по ним оглавление. */
export const withHeadings = (html: string): { content: string; headings: Heading[] } => {
  const headings: Heading[] = [];

  const content = html.replace(SECTION_HEADING, (_heading, inner: string) => {
    const id = `section-${headings.length + 1}`;
    headings.push({ id, title: headingText(inner) });

    return `<h2 id="${id}">${inner}</h2>`;
  });

  return { content, headings };
};
