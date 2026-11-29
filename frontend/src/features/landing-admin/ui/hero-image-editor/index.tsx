"use client";

import Image from "next/image";
import Button from "@/shared/ui/button";
import ConfirmModal from "@/shared/ui/confirm-modal";
import FileButton from "@/shared/ui/file-button";
import Panel from "@/shared/ui/panel";
import { useHeroImage } from "../../model/use-hero-image";
import styles from "./style.module.scss";

const IMAGE_TYPES = "image/jpeg,image/png,image/webp";

/** Картинка первого экрана главной: показывает текущую и заменяет её новой. */
const HeroImageEditor = () => {
  const { hero, pending, confirming, failed, retry, upload, askRemove, cancelRemove, remove } = useHeroImage();
  const noImage = hero !== null && !hero.image_url;

  return (
    <Panel
      title="Картинка первого экрана"
      action={
        <div className={styles.actions}>
          <FileButton accept={IMAGE_TYPES} loading={pending || !hero} onSelect={upload}>
            Загрузить картинку
          </FileButton>
          {hero?.image_url && (
            <Button variant="danger" disabled={pending} onClick={askRemove}>
              Удалить картинку
            </Button>
          )}
        </div>
      }
    >
      <p className={styles.hint}>
        JPEG, PNG или WebP до 5 МБ. Лучше всего смотрится горизонтальная картинка примерно
        1150 × 830.
      </p>

      <div className={styles.preview}>
        {hero?.image_url && (
          <Image
            src={hero.image_url}
            alt=""
            fill
            sizes="574px"
            unoptimized
            className={styles.image}
          />
        )}

        {noImage && <p className={styles.empty}>Картинка ещё не загружена</p>}
        {failed && <p className={styles.empty}>Не удалось загрузить картинку</p>}
        {failed && <Button variant="outline" onClick={retry}>Повторить загрузку</Button>}
      </div>

      <ConfirmModal
        open={confirming}
        title="Удалить картинку первого экрана?"
        text="Изображение будет удалено с главной страницы."
        confirmLabel="Удалить"
        pending={pending}
        onConfirm={remove}
        onCancel={cancelRemove}
      />
    </Panel>
  );
};

export default HeroImageEditor;
