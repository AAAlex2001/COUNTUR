"use client";

import cn from "classnames";
import dynamic from "next/dynamic";
import Image from "next/image";
import { useState } from "react";
import type { ProductImage } from "@/entities/product";
import styles from "./style.module.scss";

const PhotoViewer = dynamic(() => import("@/shared/ui/lightbox"));
const MAIN_IMAGE_SIZES = "(min-width: 1440px) 490px, (min-width: 768px) 630px, 100vw";

type GalleryProps = {
  name: string;
  images: ProductImage[];
};

/** Галерея товара: большое фото, миниатюры, которые его переключают, и просмотр на весь экран. */
const Gallery = ({ name, images }: GalleryProps) => {
  const [active, setActive] = useState(0);
  const current = images[active];

  if (!current) {
    return (
      <div className={styles.gallery}>
        <div className={styles.main} />
      </div>
    );
  }

  return (
    <div className={styles.gallery}>
      {images.length > 1 && (
        <div className={styles.thumbnails}>
          {images.map((image, index) => (
            <button
              key={image.id}
              type="button"
              className={cn(styles.thumbnail, index === active && styles.active)}
              aria-label={`Показать фото ${index + 1}`}
              aria-pressed={index === active}
              onClick={() => setActive(index)}
            >
              <Image
                src={image.url}
                alt=""
                fill
                sizes="76px"
                unoptimized
                className={styles.image}
              />
            </button>
          ))}
        </div>
      )}

      <div className={styles.main}>
        <Image
          src={current.url}
          alt={name}
          fill
          sizes={MAIN_IMAGE_SIZES}
          unoptimized
          loading="eager"
          className={styles.image}
        />

        <PhotoViewer images={images} index={active} className={styles.zoom} />
      </div>
    </div>
  );
};

export default Gallery;
