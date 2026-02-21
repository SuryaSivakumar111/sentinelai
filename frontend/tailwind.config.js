/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        // Premium black & purple luxury theme
        navy: {
          DEFAULT: '#050508',
          light: '#0A0A0F',
          lighter: '#12121A'
        },
        dark: '#0A0A0F',
        charcoal: '#12121A',
        slate: '#1A1A24',
        purple: {
          DEFAULT: '#A855F7',
          light: '#C084FC',
          dark: '#7C3AED',
          deeper: '#6D28D9',
          electric: '#D946EF'
        },
        gold: {
          DEFAULT: '#A855F7',
          light: '#C084FC',
          dark: '#7C3AED'
        },
        platinum: '#E5E4E2',
        teal: {
          DEFAULT: '#00D9B5',
          dark: '#00B89A',
          light: '#00F5CC'
        },
        emerald: {
          DEFAULT: '#059669',
          light: '#10B981'
        },
        rose: '#F43F5E',
        amber: '#F59E0B',
      },
      fontFamily: {
        'space': ['Space Grotesk', 'sans-serif'],
        'inter': ['Inter', 'sans-serif']
      },
      backgroundImage: {
        'gold-gradient': 'linear-gradient(135deg, #A855F7 0%, #C084FC 50%, #7C3AED 100%)',
        'purple-gradient': 'linear-gradient(135deg, #A855F7 0%, #C084FC 50%, #7C3AED 100%)',
        'purple-glow': 'linear-gradient(135deg, #D946EF 0%, #A855F7 50%, #7C3AED 100%)',
        'premium-gradient': 'linear-gradient(135deg, #050508 0%, #12121A 50%, #050508 100%)',
        'dark-radial': 'radial-gradient(ellipse at center, #12121A 0%, #050508 100%)',
      },
      animation: {
        'float': 'float 6s ease-in-out infinite',
        'pulse-slow': 'pulse 4s cubic-bezier(0.4, 0, 0.6, 1) infinite',
        'glow': 'glow 2s ease-in-out infinite alternate',
        'glow-gold': 'glowPurple 2s ease-in-out infinite alternate',
        'glow-purple': 'glowPurple 2s ease-in-out infinite alternate',
        'shimmer': 'shimmer 2s linear infinite',
        'bounce-slow': 'bounceSlow 3s ease-in-out infinite',
        'spin-slow': 'spin 8s linear infinite',
        'ping-slow': 'ping 3s cubic-bezier(0, 0, 0.2, 1) infinite',
        'fade-in': 'fadeIn 0.5s ease-in-out',
        'slide-up': 'slideUp 0.5s ease-out',
        'scale-in': 'scaleIn 0.3s ease-out',
      },
      keyframes: {
        float: {
          '0%, 100%': { transform: 'translateY(0)' },
          '50%': { transform: 'translateY(-10px)' },
        },
        glow: {
          '0%': { boxShadow: '0 0 20px rgba(168, 85, 247, 0.3)' },
          '100%': { boxShadow: '0 0 40px rgba(168, 85, 247, 0.6)' },
        },
        glowPurple: {
          '0%': { boxShadow: '0 0 20px rgba(168, 85, 247, 0.3), inset 0 0 20px rgba(168, 85, 247, 0.1)' },
          '100%': { boxShadow: '0 0 40px rgba(168, 85, 247, 0.5), inset 0 0 30px rgba(168, 85, 247, 0.2)' },
        },
        shimmer: {
          '0%': { backgroundPosition: '-200% 0' },
          '100%': { backgroundPosition: '200% 0' },
        },
        bounceSlow: {
          '0%, 100%': { transform: 'translateY(0)' },
          '50%': { transform: 'translateY(-20px)' },
        },
        fadeIn: {
          '0%': { opacity: '0' },
          '100%': { opacity: '1' },
        },
        slideUp: {
          '0%': { transform: 'translateY(20px)', opacity: '0' },
          '100%': { transform: 'translateY(0)', opacity: '1' },
        },
        scaleIn: {
          '0%': { transform: 'scale(0.9)', opacity: '0' },
          '100%': { transform: 'scale(1)', opacity: '1' },
        },
      },
      backdropBlur: {
        xs: '2px',
      }
    },
  },
  plugins: [],
}
