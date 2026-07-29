import React from 'react'
import { Navigate } from 'react-router-dom'
import { useAuthStore } from '../store/auth_store'

interface ProtectedRouteProps {
  children: React.ReactNode
  requiredRole?: 'ADMIN' | 'ANALYST' | 'VIEWER'
}

export default function ProtectedRoute({ children, requiredRole = 'VIEWER' }: ProtectedRouteProps) {
  const { isAuthenticated, hasPermission } = useAuthStore()

  if (!isAuthenticated) {
    return <Navigate to="/login" replace />
  }

  if (!hasPermission(requiredRole)) {
    return <Navigate to="/" replace />
  }

  return <>{children}</>
}
