import { create } from 'zustand'
import { UserProfile } from '../api/openapi_types'

interface AuthState {
  user: UserProfile | null
  token: string | null
  isAuthenticated: boolean
  setAuth: (user: UserProfile, token: string, refreshToken?: string) => void
  logout: () => void
  hasPermission: (requiredRole: 'ADMIN' | 'ANALYST' | 'VIEWER') => boolean
}

const DEFAULT_USER: UserProfile = {
  id: 'usr-admin-01',
  username: 'soc_admin',
  email: 'admin@cybershield.ai',
  role: 'ADMIN',
  is_active: true
}

export const useAuthStore = create<AuthState>((set, get) => ({
  user: DEFAULT_USER,
  token: localStorage.getItem('cybershield_token'),
  isAuthenticated: true,
  setAuth: (user: UserProfile, token: string, refreshToken?: string) => {
    localStorage.setItem('cybershield_token', token)
    if (refreshToken) localStorage.setItem('cybershield_refresh_token', refreshToken)
    set({ user, token, isAuthenticated: true })
  },
  logout: () => {
    localStorage.removeItem('cybershield_token')
    localStorage.removeItem('cybershield_refresh_token')
    set({ user: null, token: null, isAuthenticated: false })
  },
  hasPermission: (requiredRole: 'ADMIN' | 'ANALYST' | 'VIEWER') => {
    const user = get().user
    if (!user) return false
    const roleHierarchy = { ADMIN: 3, ANALYST: 2, VIEWER: 1 }
    const userLevel = roleHierarchy[user.role as keyof typeof roleHierarchy] || 1
    const reqLevel = roleHierarchy[requiredRole]
    return userLevel >= reqLevel
  }
}))
