import React from 'react';
import { ArrowLeft } from 'lucide-react';
import type { Product } from '../data/mockData';

interface SearchResultsProps {
  heading: string;
  products: Product[];
  onBackHome: () => void;
}

export const SearchResults: React.FC<SearchResultsProps> = ({
  heading,
  products,
  onBackHome,
}) => {
  return (
    <section className="results-section" aria-label="Search results">
      <div className="results-header">
        <div>
          <h1 className="results-title">Results for {heading}</h1>
          <p className="results-count">
            {products.length} {products.length === 1 ? 'product' : 'products'} found
          </p>
        </div>
        <button type="button" className="back-link-btn" onClick={onBackHome}>
          <ArrowLeft size={16} />
          <span>All categories</span>
        </button>
      </div>

      {products.length === 0 ? (
        <div className="empty-state">
          <p>No products matched &ldquo;{heading}&rdquo;.</p>
          <button type="button" className="empty-reset-btn" onClick={onBackHome}>
            Browse categories instead
          </button>
        </div>
      ) : (
        <div className="results-grid">
          {products.map((product) => (
            <article key={product.id} className="product-card">
              <div className="product-image-wrap">
                <img
                  src={product.image}
                  alt={product.name}
                  className="product-image"
                  loading="lazy"
                />
              </div>
              <div className="product-meta">
                <span className="product-badge">{product.category}</span>
                <h3 className="product-title">{product.name}</h3>
                <p className="product-subtitle">{product.subtitle}</p>
              </div>
            </article>
          ))}
        </div>
      )}
    </section>
  );
};
