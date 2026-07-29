import { create } from 'zustand'

export type ThemeMode = 'dark' | 'light' | 'high-contrast'

interface ThemeState {
  theme: ThemeMode
  setTheme: (theme: ThemeMode) => void
}

export const useThemeStore = create<ThemeState>((set) => ({
  theme: (localStorage.getItem('cybershield_theme') as ThemeMode) || 'dark',
  setTheme: (theme) => {
    localStorage.setItem('cybershield_theme', theme)
    set({ theme })
  }
}))
