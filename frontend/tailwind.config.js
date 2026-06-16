/** @type {import('tailwindcss').Config} */
module.exports = {
  content: ['./index.html', './src/**/*.{vue,js,ts,jsx,tsx}'],
  theme: {
    extend: {
      colors: {
        cyber: '#00d4ff',
        'neon-cyan': '#67e8f9',
        'deep-space': '#07111f',
        'grid-dark': '#0b1320',
        'neural-purple': '#a78bfa',
      },
      boxShadow: {
        'glow-cyber': '0 0 25px rgba(0, 212, 255, 0.35)',
        'glow-purple': '0 0 25px rgba(168, 85, 247, 0.35)',
      },
      backdropBlur: {
        glass: '12px',
      },
      backgroundImage: {
        'gradient-cyber': 'linear-gradient(135deg, #07111f 0%, #0f172a 45%, #111827 100%)',
      },
    },
  },
  plugins: [
    require('@tailwindcss/typography'), // <-- Added this line
  ],
}