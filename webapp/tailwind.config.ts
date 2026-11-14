/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    './src/pages/**/*.{js,ts,jsx,tsx,mdx}',
    './src/components/**/*.{js,ts,jsx,tsx,mdx}',
    './src/app/**/*.{js,ts,jsx,tsx,mdx}',
  ],
  theme: {
    extend: {
      colors: {
        parchment: {
          50: '#FDFBF7',
          100: '#F5F0E8',
          200: '#E8E0D0',
          300: '#D4C8B0',
          400: '#B8A888',
          500: '#9C8C6C',
          600: '#7D6E54',
          700: '#5E5240',
          800: '#443D2E',
          900: '#2D281E',
        },
        ink: {
          50: '#F8F7F5',
          100: '#EBE8E3',
          200: '#D4CFC7',
          300: '#B8ADA0',
          400: '#948778',
          500: '#7A6D5E',
          600: '#63584C',
          700: '#4F463D',
          800: '#3D372E',
          900: '#2E261E',
        },
        blue: '#1E4F7B',
        gold: '#B8860B',
        crimson: '#8B1A1A',
        sage: '#5D7B5D',
        accent: {
          blue: '#1E4F7B',
          gold: '#B8860B',
          crimson: '#8B1A1A',
          sage: '#5D7B5D',
        },
      },
      fontFamily: {
        serif: ['Georgia', 'Cambria', 'Times New Roman', 'serif'],
        sans: ['Inter', 'system-ui', 'sans-serif'],
        mono: ['JetBrains Mono', 'Fira Code', 'monospace'],
      },
      typography: (theme: any) => ({
        DEFAULT: {
          css: {
            color: theme('colors.ink.800'),
            maxWidth: 'none',
            h1: { color: theme('colors.ink.900'), fontWeight: '700' },
            h2: { color: theme('colors.ink.800'), fontWeight: '600' },
            h3: { color: theme('colors.ink.700'), fontWeight: '600' },
            a: { color: theme('colors.accent.blue'), textDecoration: 'none' },
            'a:hover': { textDecoration: 'underline' },
            code: { backgroundColor: theme('colors.parchment.200'), padding: '0.125rem 0.25rem', borderRadius: '0.25rem' },
            'code::before': { content: '""' },
            'code::after': { content: '""' },
          },
        },
      }),
    },
  },
  plugins: [],
}