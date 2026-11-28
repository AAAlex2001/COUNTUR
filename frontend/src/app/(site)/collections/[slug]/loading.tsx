import { CollectionLoading } from "@/widgets/collection";

/** Показывается, пока сервер собирает страницу подборки. */
export default function Loading() {
  return (
    <main>
      <CollectionLoading />
    </main>
  );
}
