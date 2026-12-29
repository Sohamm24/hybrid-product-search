import { useMemo, useState } from 'react';
import { MapPin, ShoppingCart, User } from 'lucide-react';
import { SearchBar } from './components/SearchBar';
import { BrowseCategories } from './components/BrowseCategories';
import { SearchResults } from './components/SearchResults';
import {
  filterProducts,
  type Category,
  type Product,
} from './data/mockData';

type ViewMode = 'home' | 'results';

export function App() {
  const [query, setQuery] = useState('');
  const [submittedQuery, setSubmittedQuery] = useState('');
  const [selectedCategory, setSelectedCategory] = useState<Category | null>(null);
  const [view, setView] = useState<ViewMode>('home');

  const autocompleteSuggestions = useMemo(() => {
    if (!query.trim()) return [];
    return filterProducts(query);
  }, [query]);

  const resultProducts = useMemo(() => {
    if (selectedCategory) {
      return filterProducts('', selectedCategory.id);
    }
    return filterProducts(submittedQuery);
  }, [selectedCategory, submittedQuery]);

  const handleSubmitSearch = (searchTerm: string) => {
    setSelectedCategory(null);
    setSubmittedQuery(searchTerm);
    setQuery(searchTerm);
    setView('results');
  };

  const handleSelectSuggestion = (product: Product) => {
    setSelectedCategory(null);
    setSubmittedQuery(product.name);
    setQuery(product.name);
    setView('results');
  };

  const handleSelectCategory = (category: Category) => {
    setSelectedCategory(category);
    setSubmittedQuery('');
    setQuery('');
    setView('results');
  };

  const handleClearOrBack = () => {
    setQuery('');
    setSubmittedQuery('');
    setSelectedCategory(null);
    setView('home');
  };

  const resultsHeading = selectedCategory
    ? selectedCategory.name
    : submittedQuery || query;

  return (
    <div className="page-shell">
      <div className="gradient-backdrop" aria-hidden="true" />
      <main className="page-container">
        <header className="top-header">
          <div className="delivery-address" aria-label="Delivery estimate and location">
            <div className="delivery-time-row">
              <MapPin className="delivery-pin" size={16} strokeWidth={2.2} aria-hidden="true" />
              <span className="delivery-time">21 Minutes</span>
            </div>
            <span className="delivery-location">Delivering Home</span>
          </div>

          <div className="header-search">
            <SearchBar
              query={query}
              onQueryChange={setQuery}
              onSubmitSearch={handleSubmitSearch}
              onSelectSuggestion={handleSelectSuggestion}
              onClear={handleClearOrBack}
              suggestions={autocompleteSuggestions}
            />
          </div>

          <div className="header-actions" aria-hidden="true">
            <span className="header-icon-item">
              <ShoppingCart size={23} strokeWidth={2} />
            </span>
            <span className="header-icon-item">
              <User size={23} strokeWidth={2} />
            </span>
          </div>
        </header>

        {view === 'home' ? (
          <>
            <section className="glass-banner" aria-label="Everything you need">
              <p className="glass-banner-title">Everything you need, All in One Place</p>
              <p className="glass-banner-subtitle">
                Groceries, daily essentials &amp; more delivered to your door
              </p>
            </section>
            <BrowseCategories onSelectCategory={handleSelectCategory} />
          </>
        ) : (
          <SearchResults
            heading={resultsHeading}
            products={resultProducts}
            onBackHome={handleClearOrBack}
          />
        )}
      </main>
    </div>
  );
}

export default App;
