import type { Metadata } from 'next';
import './globals.css';
import UnifiedNavbar from '@/components/UnifiedNavbar';

// TR-08 / F-14 fix: no next/font/google here.
// The Google Fonts fetch happens at build time and fails in an offline or
// sandboxed environment (FetchError on fonts.googleapis.com). The type stack
// is declared locally in globals.css as --font-inter and in the Tailwind
// 'sans' family, so the visual result is unchanged with zero network access.

export const metadata: Metadata = {
  title: 'StudyForge Sovereign - MPPSC Multi-Subject Book Factory',
  description: 'Multi-Agent Book Creation Pipeline for Civil Services',
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en" className="antialiased">
      <body className="font-sans bg-parchment-50 text-ink-800 min-h-screen flex flex-col">
        <UnifiedNavbar />
        <main className="flex-1">
          {children}
        </main>
      </body>
    </html>
  );
}
