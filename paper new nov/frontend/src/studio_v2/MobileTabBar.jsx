import React from 'react';
import { BookOpen, BarChart3, Zap, Bell, Settings } from 'lucide-react';

const TAB_ITEMS = [
  { id: 'library', label: 'Library', icon: BookOpen },
  { id: 'reports', label: 'Reports', icon: BarChart3 },
  { id: 'prompt', label: 'AI Runner', icon: Zap },
  { id: 'alerts', label: 'Alerts', icon: Bell },
  { id: 'settings', label: 'Settings', icon: Settings },
];

export default function MobileTabBar({
  shellView = 'library',
  onSelect = null,
  onPrompt = null,
  onAlerts = null,
}) {
  return (
    <nav
      role="tablist"
      aria-label="Mobile navigation"
      className="mobile-tab-bar md:hidden"
    >
      {TAB_ITEMS.map((item) => {
        const Icon = item.icon;
        const isActive = shellView === item.id;
        const handleClick = () => {
          if (item.id === 'prompt' && onPrompt) {
            onPrompt();
            return;
          }
          if (item.id === 'alerts' && onAlerts) {
            onAlerts();
            return;
          }
          if (onSelect) onSelect(item.id);
        };
        return (
          <button
            key={item.id}
            type="button"
            role="tab"
            aria-selected={isActive}
            aria-label={item.label}
            onClick={handleClick}
            className={`flex flex-col items-center justify-center gap-0.5 transition-all duration-200 min-w-[44px] min-h-[44px] px-2 py-1.5 rounded-lg focus-ring ${
              isActive
                ? 'text-[var(--primary)] bg-[var(--primary)]/10'
                : 'text-[var(--muted-foreground)] hover:text-[var(--text)] hover:bg-[var(--muted-bg)]'
            }`}
            style={{ touchAction: 'manipulation' }}
          >
            <Icon size={20} aria-hidden="true" />
            <span className="text-[10px] font-medium leading-none whitespace-nowrap">{item.label}</span>
          </button>
        );
      })}
    </nav>
  );
}