import React, { useState } from 'react';
import {
  BookOpen, Layers, BarChart3, Settings, Sparkles, Plus, Sun, Moon,
} from 'lucide-react';
import brandMark from '../assets/brand/sinha_c5_faces_pure.svg';

// Hover-expand icon rail: 68px collapsed, 232px expanded. Labels animate with
// transform/opacity only; the panel width transition is on a fixed element so
// the content column never reflows.
const RAIL_ITEMS = [
  { id: 'library', label: 'Library', icon: BookOpen },
  { id: 'reports', label: 'Reports & Allure', icon: BarChart3 },
  { id: 'series', label: 'Series & Repos', icon: Layers },
  { id: 'prompt', label: 'AI Prompt & CrewAI', icon: Sparkles },
  { id: 'settings', label: 'Settings', icon: Settings },
];

export default function NavRail({
  activeId = 'library',
  onSelect = null,
  books = [],
  activeBookSlug = null,
  theme = 'light',
  onToggleTheme = null,
  onAddSource = null,
  logoSvg = null,
}) {
  const [expanded, setExpanded] = useState(false);

  return (
    <aside
      className="nav-rail"
      aria-label="Studio navigation"
      onMouseEnter={() => setExpanded(true)}
      onMouseLeave={() => setExpanded(false)}
      onFocus={() => setExpanded(true)}
      onBlur={(e) => {
        if (!e.currentTarget.contains(e.relatedTarget)) setExpanded(false);
      }}
    >
      <div className="nav-rail__panel" data-expanded={expanded ? 'true' : 'false'}>
        <div className="nav-rail__brand" aria-hidden="true">
          {logoSvg ? (
            <span className="nav-rail__mark" dangerouslySetInnerHTML={{ __html: logoSvg }} />
          ) : (
            <img
              src={brandMark}
              width={36}
              height={36}
              alt=""
              aria-hidden="true"
              className="nav-rail__mark-img"
            />
          )}
          <span className="nav-rail__label">Learning Studio</span>
        </div>

        <nav className="nav-rail__items">
          {RAIL_ITEMS.map((item) => {
            const Icon = item.icon;
            const isActive = activeId === item.id;
            return (
              <button
                key={item.id}
                type="button"
                onClick={() => onSelect && onSelect(item.id)}
                aria-current={isActive ? 'page' : undefined}
                title={item.label}
                className={`nav-rail__item max-md:min-h-[44px] ${isActive ? 'nav-rail__item--active' : ''}`}
              >
                <Icon size={18} aria-hidden="true" />
                <span className="nav-rail__label">{item.label}</span>
              </button>
            );
          })}
        </nav>

        {books.length > 0 && (
          <div className="nav-rail__books" aria-label="Active books">
            {books.slice(0, 8).map((book) => (
              <button
                key={book.slug}
                type="button"
                className={`nav-rail__book ${book.slug === activeBookSlug ? 'nav-rail__book--active' : ''}`}
                title={book.title}
                onClick={() => onSelect && onSelect('library', book.slug)}
              >
                <span
                  className="nav-rail__dot"
                  data-health={book.healthState || 'healthy'}
                  aria-hidden="true"
                />
                <span className="nav-rail__label">{book.title}</span>
              </button>
            ))}
          </div>
        )}

        <div className="nav-rail__footer">
          <button type="button" onClick={onAddSource} className="nav-rail__item" title="Add Source / Book">
            <Plus size={18} aria-hidden="true" />
            <span className="nav-rail__label">Add Source / Book</span>
          </button>
          <button
            type="button"
            onClick={onToggleTheme}
            className="nav-rail__item"
            title={theme === 'dark' ? 'Switch to Matte Linen' : 'Switch to Matte Dark'}
          >
            {theme === 'dark' ? <Sun size={18} aria-hidden="true" /> : <Moon size={18} aria-hidden="true" />}
            <span className="nav-rail__label">{theme === 'dark' ? 'Matte Linen' : 'Matte Dark'}</span>
          </button>
        </div>
      </div>
    </aside>
  );
}
