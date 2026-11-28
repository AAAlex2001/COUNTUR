type JsonLdProps = {
  data: object;
};

/** Добавить на страницу структурированные данные для поисковых систем. */
const JsonLd = ({ data }: JsonLdProps) => (
  <script
    type="application/ld+json"
    dangerouslySetInnerHTML={{ __html: JSON.stringify(data).replaceAll("<", "\\u003c") }}
  />
);

export default JsonLd;
