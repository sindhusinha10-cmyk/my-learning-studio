import type { Metadata } from 'next';
import { Inter } from 'next/font/google';
import './globals.css';
import UnifiedNavbar from '@/components/UnifiedNavbar';

const inter = Inter({ subsets: ['latin'], variable: '--font-inter' });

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
    <html lang="en" className={`${inter.variable} antialiased`}>
      <body className="font-sans bg-parchment-50 text-ink-800 min-h-screen flex flex-col">
        <UnifiedNavbar />
        <main className="flex-1">
          {children}
        </main>
      </body>
    </html>
  );
}
