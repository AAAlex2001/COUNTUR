"use client";

import { useId, useState } from "react";
import type { ProductSpec, ReviewList } from "@/entities/product";
import { ProductReviews } from "@/features/product-reviews";
import SpecsTable from "../specs-table";
import styles from "./style.module.scss";

type ProductTabsProps = {
  slug: string;
  specs: ProductSpec[];
  description: string | null;
  reviews: ReviewList;
};

/** Вкладки страницы товара: характеристики, описание и отзывы. */
const ProductTabs = ({ slug, specs, description, reviews }: ProductTabsProps) => {
  const [activeTab, setActiveTab] = useState("specs");
  const tabGroup = useId();

  const tabs = [
    { id: "specs", label: "Характеристики" },
    { id: "description", label: "Описание" },
    { id: "reviews", label: reviews.total ? `Отзывы ${reviews.total}` : "Отзывы" },
  ];
  const descriptionText = description || "Описание пока не добавлено.";

  return (
    <div className={styles.tabs}>
      <div className={styles.list} role="radiogroup" aria-label="Раздел карточки товара">
        {tabs.map((tab) => (
          <label key={tab.id} className={styles.tab} id={`${tabGroup}-${tab.id}`}>
            <input
              type="radio"
              name={tabGroup}
              value={tab.id}
              checked={activeTab === tab.id}
              onChange={() => setActiveTab(tab.id)}
            />
            {tab.label}
          </label>
        ))}
      </div>

      <section aria-labelledby={`${tabGroup}-${activeTab}`}>
        {activeTab === "specs" && <SpecsTable specs={specs} />}

        {activeTab === "description" && (
          <div className={styles.description}>{descriptionText}</div>
        )}

        {activeTab === "reviews" && <ProductReviews slug={slug} initial={reviews} />}
      </section>
    </div>
  );
};

export default ProductTabs;
