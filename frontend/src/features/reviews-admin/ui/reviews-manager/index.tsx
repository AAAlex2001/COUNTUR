"use client";

import Button from "@/shared/ui/button";
import ConfirmModal from "@/shared/ui/confirm-modal";
import LoadingArea from "@/shared/ui/loading-area";
import Pagination from "@/shared/ui/pagination";
import Panel from "@/shared/ui/panel";
import { useAdminReviews } from "../../model/use-admin-reviews";
import ReviewCard from "../review-card";
import ReviewEditor from "../review-editor";
import styles from "./style.module.scss";

type ReviewsManagerProps = {
  productId: number;
};

/** Отзывы товара в админке: правка, показ на сайте, удаление и листание страниц. */
const ReviewsManager = ({ productId }: ReviewsManagerProps) => {
  const reviews = useAdminReviews(productId);
  const { state, editor } = reviews;
  const isEmpty = !state.loading && !state.failed && state.list.total === 0;
  const retry = () => reviews.openPage(state.page);

  return (
    <Panel title="Отзывы">
      {state.failed && <p className={styles.empty}>Не удалось загрузить отзывы.</p>}
      {state.failed && (
        <Button variant="outline" onClick={retry}>
          Загрузить отзывы ещё раз
        </Button>
      )}
      {isEmpty && <p className={styles.empty}>У товара пока нет отзывов.</p>}

      <LoadingArea loading={state.loading}>
        <ul className={styles.list}>
          {state.list.reviews.map((review) => (
            <li className={styles.item} key={review.id}>
              {review.id === state.editingId ? (
                <ReviewEditor
                  fields={state.fields}
                  pending={state.pending}
                  onChange={editor.changeFields}
                  onSave={editor.saveEdit}
                  onCancel={editor.closeEdit}
                />
              ) : (
                <ReviewCard
                  review={review}
                  pending={state.pending}
                  onEdit={() => editor.openEdit(review)}
                  onToggle={() => editor.togglePublished(review)}
                  onRemove={() => reviews.askRemove(review.id)}
                />
              )}
            </li>
          ))}
        </ul>
      </LoadingArea>

      <Pagination
        page={state.page}
        pages={reviews.pages}
        disabled={state.loading || state.pending}
        onChange={reviews.openPage}
      />

      <ConfirmModal
        open={state.removingId !== null}
        title="Удалить отзыв?"
        text="Отзыв пропадёт с сайта, вернуть его не получится."
        confirmLabel="Удалить"
        pending={state.pending}
        onConfirm={reviews.remove}
        onCancel={reviews.cancelRemove}
      />
    </Panel>
  );
};

export default ReviewsManager;
