'use client';

import Link from 'next/link';
import { usePathname } from 'next/navigation';
import { 
  BookOpen, 
  Layers, 
  Cpu, 
  FileCode, 
  LayoutDashboard,
  ExternalLink,
  Sparkles
} from 'lucide-react';
import { cn } from '@/lib/utils';

export default function UnifiedNavbar() {
  const pathname = usePathname();

  const navLinks = [
    {
      name: 'Overview',
      href: '/',
      icon: LayoutDashboard,
      active: pathname === '/'
    },
    {
      name: 'Polity Hub',
      href: '/subject/polity',
      icon: BookOpen,
      active: pathname === '/subject/polity'
    },
    {
      name: 'Blueprints Directory',
      href: '/subject/polity/blueprints',
      icon: Layers,
      active: pathname.startsWith('/subject/polity/blueprints')
    },
    {
      name: 'FastAPI Studio (Port 8095)',
      href: '/fastapi/blueprint?chapter=01&level=subtopic',
      icon: Cpu,
      external: true,
      active: false
    },
    {
      name: 'Prompt Generator',
      href: '/fastapi/forge-prompt-generator.html',
      icon: Sparkles,
      external: true,
      active: false
    }
  ];

  return (
    <header className="sticky top-0 z-50 bg-slate-900 text-slate-100 border-b border-slate-800 shadow-md">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
        <div className="flex items-center justify-between h-14">
          <div className="flex items-center gap-6">
            <Link href="/" className="flex items-center gap-2 group">
              <span className="w-8 h-8 rounded-lg bg-blue-600 flex items-center justify-center font-black text-white text-base shadow-sm group-hover:bg-blue-500 transition-colors">
                SF
              </span>
              <div className="flex flex-col">
                <span className="text-sm font-black tracking-tight leading-none text-white">
                  StudyForge Sovereign
                </span>
                <span className="text-[10px] font-semibold text-slate-400 tracking-wider uppercase leading-none mt-1">
                  Multi-Subject Monorepo
                </span>
              </div>
            </Link>

            <nav className="hidden md:flex items-center gap-1">
              {navLinks.map((item) => {
                const Icon = item.icon;
                return (
                  <Link
                    key={item.name}
                    href={item.href}
                    target={item.external ? '_blank' : undefined}
                    className={cn(
                      'flex items-center gap-1.5 px-3 py-1.5 rounded-md text-xs font-semibold transition-all',
                      item.active
                        ? 'bg-blue-600 text-white shadow-sm'
                        : 'text-slate-300 hover:text-white hover:bg-slate-800/80'
                    )}
                  >
                    <Icon className="w-3.5 h-3.5" />
                    <span>{item.name}</span>
                    {item.external && <ExternalLink className="w-2.5 h-2.5 text-slate-400 opacity-70" />}
                  </Link>
                );
              })}
            </nav>
          </div>

          <div className="flex items-center gap-3">
            <span className="inline-flex items-center gap-1.5 px-2.5 py-1 rounded-full text-[11px] font-semibold bg-emerald-950/80 text-emerald-400 border border-emerald-800/80">
              <span className="w-1.5 h-1.5 rounded-full bg-emerald-500 animate-pulse" />
              Sovereign Node: 3000 &bull; 8095
            </span>
            <span className="text-xs font-mono text-slate-400 border-l border-slate-700 pl-3 hidden sm:inline">
              arena/fee670f7-mp
            </span>
          </div>
        </div>
      </div>
    </header>
  );
}
