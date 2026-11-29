"use client";

import lightGallery from "lightgallery";
import type { LightGallery } from "lightgallery/lightgallery";
import lgThumbnail from "lightgallery/plugins/thumbnail";
import { useEffect, useRef } from "react";
import IconButton from "@/shared/ui/icon-button";
import { MaximizeIcon } from "@/shared/ui/icons";
import "lightgallery/css/lightgallery.css";
import "lightgallery/css/lg-thumbnail.css";

type LightboxProps = {
  images: { url: string }[];
  index: number;
  className?: string;
};

/** Кнопка, которая открывает выбранную фотографию в полноэкранной галерее lightGallery. */
const Lightbox = ({ images, index, className }: LightboxProps) => {
  const container = useRef<HTMLDivElement>(null);
  const gallery = useRef<LightGallery | null>(null);

  useEffect(() => {
    if (!container.current) return;

    const viewer = lightGallery(container.current, {
      dynamic: true,
      dynamicEl: images.map(({ url }) => ({ src: url, thumb: url })),
      plugins: [lgThumbnail],
      download: false,
      hideScrollbar: true,
    });

    gallery.current = viewer;
    return () => {
      gallery.current = null;
      viewer.destroy();
    };
  }, [images]);

  return (
    <div ref={container} className={className}>
      <IconButton
        tone="outline"
        ariaLabel="Открыть фото на весь экран"
        onClick={() => gallery.current?.openGallery(index)}
      >
        <MaximizeIcon />
      </IconButton>
    </div>
  );
};

export default Lightbox;
