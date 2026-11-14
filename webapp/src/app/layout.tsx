import type { Metadata } from 'next';
import { Inter } from 'next/font/google';
import './globals.css';

const inter = Inter({ subsets: ['latin'], variable: '--font-inter' });

export const metadata: Metadata = {
  title: 'THE FORGE  -  MPPSC Book Factory',
  description: 'Multi-Agent Book Creation Pipeline for Civil Services',
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en" className={`${inter.variable} antialiased`}>
      <body className="font-sans bg-parchment-50 text-ink-800 min-h-screen">
        {children}
      </body>
    </html>
  );
}