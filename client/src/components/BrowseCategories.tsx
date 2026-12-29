import React, { useEffect, useState } from 'react';
import { CATEGORIES, type Category } from '../data/mockData';

interface ApiCategory {
  id: number;
  name: string;
  image: string | null;
}

interface BrowseCategoriesProps {
  onSelectCategory: (category: Category) => void;
}

const API_BASE_URL = import.meta.env.VITE_API_URL ?? 'http://localhost:8000';

export const BrowseCategories: React.FC<BrowseCategoriesProps> = ({
  onSelectCategory,
}) => {
  const [categories, setCategories] = useState<Category[]>(CATEGORIES);

  useEffect(() => {
    const controller = new AbortController();

    async function loadCategories() {
      try {
        const res = await fetch(`${API_BASE_URL}/api/categories/?limit=16`, {
          signal: controller.signal,
        });
        if (!res.ok) return;
        const data: ApiCategory[] = await res.json();
        if (data.length === 0) return;

        setCategories(
          data.map((item, idx) => ({
            id: String(item.id),
            name: item.name,
            image: item.image || '/images/cat-pantry.jpg',
            group: idx < 8 ? 'left' : 'right',
          }))
        );
      } catch (err) {
        if ((err as Error).name !== 'AbortError') {
          // Keep fallback categories if API is unreachable
        }
      }
    }

    loadCategories();
    return () => controller.abort();
  }, []);

  const leftCategories = categories.slice(0, 8);
  const rightCategories = categories.slice(8, 16);

  const renderGroup = (items: Category[]) => (
    <div className="category-group-box">
      <div className="category-grid">
        {items.map((category) => (
          <button
            key={category.id}
            type="button"
            className="category-card"
            onClick={() => onSelectCategory(category)}
          >
            <div className="category-image-wrap">
              <img
                src={category.image}
                alt={category.name}
                className="category-image"
                loading="lazy"
              />
            </div>
            <div className="category-name">{category.name}</div>
          </button>
        ))}
      </div>
    </div>
  );

  return (
    <section className="browse-section" aria-label="Browse by category">
      <h2 className="browse-heading">browse by category</h2>
      <div className="category-groups-row">
        {renderGroup(leftCategories)}
        {renderGroup(rightCategories)}
      </div>
    </section>
  );
};
