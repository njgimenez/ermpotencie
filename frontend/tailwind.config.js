/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{vue,js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        primary: '#9E693E',
        secondary: '#B38B4B',
        'coral-button': '#FF6B6B',
        'logo-border': 'rgb(225, 197, 174)',
        'footer-dark': 'rgb(62, 45, 32)',
        brand: '#B38B4B',
        'brand-dark': '#9E693E',
      },
    },
  },
  plugins: [],
  safelist: [
    'bg-[#1a5f7a]',
    'bg-[#2c88b0]',
    'bg-[#f8b400]',
    'text-[#1a5f7a]',
    'text-[#2c88b0]',
    'text-[#f8b400]',
    'hover:bg-[#1a5f7a]',
    'hover:bg-[#2c88b0]',
    'hover:bg-[#f8b400]',
    'hover:text-[#1a5f7a]',
    'hover:text-[#2c88b0]',
    'hover:text-[#f8b400]',
    'bg-coral-button',
    'hover:bg-coral-button',
    'focus:ring-coral-button',
    'focus:border-coral-button',
    'border-logo-border',
    'bg-footer-dark',
  ]
} 