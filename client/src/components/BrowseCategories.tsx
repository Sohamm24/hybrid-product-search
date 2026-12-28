import React from 'react';
import { CATEGORIES, type Category } from '../data/mockData';

interface BrowseCategoriesProps {
  onSelectCategory: (category: Category) => void;
}

export const BrowseCategories: React.FC<BrowseCategoriesProps> = ({
  onSelectCategory,
}) => {
  const leftCategories = CATEGORIES.filter((c) => c.group === 'left');
  const rightCategories = CATEGORIES.filter((c) => c.group === 'right');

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
