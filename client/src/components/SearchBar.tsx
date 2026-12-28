import React, { useEffect, useRef, useState } from 'react';
import { Search, X } from 'lucide-react';
import type { Product } from '../data/mockData';

interface SearchBarProps {
  query: string;
  onQueryChange: (value: string) => void;
  onSubmitSearch: (searchTerm: string) => void;
  onSelectSuggestion: (product: Product) => void;
  onClear: () => void;
  suggestions: Product[];
}

export const SearchBar: React.FC<SearchBarProps> = ({
  query,
  onQueryChange,
  onSubmitSearch,
  onSelectSuggestion,
  onClear,
  suggestions,
}) => {
  const [isOpen, setIsOpen] = useState(false);
  const [activeIndex, setActiveIndex] = useState<number>(-1);
  const containerRef = useRef<HTMLDivElement>(null);
  const inputRef = useRef<HTMLInputElement>(null);

  const visibleSuggestions = suggestions.slice(0, 6);
  const showDropdown = isOpen && query.trim().length > 0 && visibleSuggestions.length > 0;

  useEffect(() => {
    const handleClickOutside = (event: MouseEvent) => {
      if (containerRef.current && !containerRef.current.contains(event.target as Node)) {
        setIsOpen(false);
      }
    };
    document.addEventListener('mousedown', handleClickOutside);
    return () => document.removeEventListener('mousedown', handleClickOutside);
  }, []);

  useEffect(() => {
    setActiveIndex(visibleSuggestions.length > 0 ? 0 : -1);
  }, [query, visibleSuggestions.length]);

  const handleKeyDown = (event: React.KeyboardEvent<HTMLInputElement>) => {
    if (event.key === 'ArrowDown') {
      event.preventDefault();
      if (!isOpen) setIsOpen(true);
      setActiveIndex((prev) => (prev + 1) % visibleSuggestions.length);
    } else if (event.key === 'ArrowUp') {
      event.preventDefault();
      if (!isOpen) setIsOpen(true);
      setActiveIndex((prev) =>
        prev <= 0 ? visibleSuggestions.length - 1 : prev - 1
      );
    } else if (event.key === 'Enter') {
      event.preventDefault();
      if (showDropdown && activeIndex >= 0 && visibleSuggestions[activeIndex]) {
        const selected = visibleSuggestions[activeIndex];
        setIsOpen(false);
        onSelectSuggestion(selected);
      } else if (query.trim()) {
        setIsOpen(false);
        onSubmitSearch(query.trim());
      }
    } else if (event.key === 'Escape') {
      setIsOpen(false);
      inputRef.current?.blur();
    }
  };

  return (
    <div className="search-wrapper" ref={containerRef}>
      <div className={`search-bar ${showDropdown ? 'search-bar--active' : ''}`}>
        <Search className="search-icon" size={19} strokeWidth={2} aria-hidden="true" />
        <input
          ref={inputRef}
          type="text"
          className="search-input"
          value={query}
          placeholder="search for over 30,000 products"
          aria-label="Search products"
          aria-autocomplete="list"
          aria-expanded={showDropdown}
          aria-controls="autocomplete-listbox"
          onFocus={() => setIsOpen(true)}
          onChange={(e) => {
            onQueryChange(e.target.value);
            setIsOpen(true);
          }}
          onKeyDown={handleKeyDown}
        />
        {query && (
          <button
            type="button"
            className="search-clear-btn"
            aria-label="Clear search"
            onClick={() => {
              onClear();
              setIsOpen(false);
              inputRef.current?.focus();
            }}
          >
            <X size={16} />
          </button>
        )}
      </div>

      {showDropdown && (
        <ul
          id="autocomplete-listbox"
          className="autocomplete-dropdown"
          role="listbox"
        >
          {visibleSuggestions.map((item, index) => (
            <li
              key={item.id}
              role="option"
              aria-selected={index === activeIndex}
              className={`autocomplete-item ${
                index === activeIndex ? 'autocomplete-item--active' : ''
              }`}
              onMouseEnter={() => setActiveIndex(index)}
              onMouseDown={(e) => {
                e.preventDefault();
                setIsOpen(false);
                onSelectSuggestion(item);
              }}
            >
              <img
                src={item.image}
                alt={item.name}
                className="autocomplete-thumb"
              />
              <span className="autocomplete-label">{item.name}</span>
            </li>
          ))}
        </ul>
      )}
    </div>
  );
};
